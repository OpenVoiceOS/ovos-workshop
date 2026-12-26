#!/usr/bin/env python3
"""Compare the tables and code blocks of README.md and docs/ with the source.

It reads the source as text and never imports the package. A table is checked
when a `<!-- check: KIND ARGS -->` comment comes before it.
"""
import ast
import re
import sys
import tomllib
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "ovos_workshop"
LOCALE = PACKAGE / "locale"
PAGES = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
MARKER = re.compile(r"<!-- check: ([a-z]+)([^>]*?) -->")
SPAN = re.compile(r"`([^`]+)`")
BLOCK = re.compile(r"^```python\n(.*?)^```", re.S | re.M)


@lru_cache(maxsize=None)
def tree(path):
    return ast.parse((ROOT / path).read_text(encoding="utf-8"))


def table_after(text, position):
    """The cells of each body row of the first table after `position`."""
    rows = []
    for line in text[position:].splitlines():
        if line.startswith("|"):
            rows.append([cell.strip() for cell in line.strip("|").split("|")])
        elif rows:
            break
    return rows[2:]


def plain(cell):
    return cell.strip("`")


def signature(function, is_method):
    args = function.args
    positional = args.posonlyargs + args.args
    defaults = [None] * (len(positional) - len(args.defaults)) + args.defaults
    static = any(getattr(d, "id", "") == "staticmethod"
                 for d in function.decorator_list)
    pairs = list(zip(positional, defaults))[1 if is_method and not static else 0:]
    if args.vararg:
        pairs.append((ast.arg("*" + args.vararg.arg), None))
    elif args.kwonlyargs:
        pairs.append((ast.arg("*"), None))
    pairs += zip(args.kwonlyargs, args.kw_defaults)
    if args.kwarg:
        pairs.append((ast.arg("**" + args.kwarg.arg), None))
    text = ", ".join(a.arg if d is None else f"{a.arg}={ast.unparse(d)}"
                     for a, d in pairs)
    return f"{function.name}({text})"


def class_node(path, name):
    return next(n for n in tree(path).body
                if isinstance(n, ast.ClassDef) and n.name == name)


def signatures(path, owner):
    body = tree(path).body if owner == "-" else class_node(path, owner).body
    found = {}
    for node in body:
        if isinstance(node, ast.FunctionDef):
            # a property setter shares its name with the getter
            found.setdefault(node.name, signature(node, owner != "-"))
    return found


def defaults(paths):
    """{settings key: the defaults that the code gives it}"""
    found = {}

    def key_of(node):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr == "get" and node.args
                and isinstance(node.args[0], ast.Constant)):
            return node.args[0].value
        return None

    for path in paths:
        for node in ast.walk(tree(path)):
            if key_of(node) is not None and len(node.args) > 1:
                found.setdefault(key_of(node), set()).add(ast.unparse(node.args[1]))
            if isinstance(node, ast.BoolOp) and isinstance(node.op, ast.Or) \
                    and isinstance(node.values[-1], ast.Constant):
                for value in node.values[:-1]:
                    if key_of(value) is not None:
                        found.setdefault(key_of(value), set()).add(
                            ast.unparse(node.values[-1]))
    return found


def resource_extensions():
    return {node.args[1].value
            for node in ast.walk(tree("ovos_workshop/resource_files.py"))
            if isinstance(node, ast.Call)
            and getattr(node.func, "id", "") == "ResourceType"
            and len(node.args) > 1}


def check_table(kind, args, text, end, fail):
    rows = table_after(text, end)
    if kind == "signatures":
        path, owner = args
        real = signatures(path, owner)
        for row in rows:
            written = plain(row[0])
            name = written.split("(")[0]
            if real.get(name) != written:
                fail(f"{written} is not the signature in {path}: {real.get(name)}")
    elif kind == "defaults":
        real = defaults(args)
        for row in rows:
            key, default = plain(row[0]), plain(row[1])
            if default not in real.get(key, set()):
                fail(f"{key}: default {default}, the code has {real.get(key)}")
    elif kind == "classes":
        for row in rows:
            name = plain(row[0])
            module = plain(row[1]).replace(".", "/") + ".py"
            bases = [b.id for b in class_node(module, name).bases
                     if isinstance(b, ast.Name)]
            written = SPAN.findall(row[2])
            if bases != written:
                fail(f"{name}: bases {written}, the code has {bases}")
    elif kind == "restypes":
        written = {plain(row[0]) for row in rows}
        if written != resource_extensions():
            fail(f"extensions differ: {written ^ resource_extensions()}")
    elif kind == "enum":
        path, name = args
        real = [n.value.value for n in class_node(path, name).body
                if isinstance(n, ast.Assign)]
        written = [plain(row[0]) for row in rows]
        if sorted(real) != sorted(written):
            fail(f"{name}: {written}, the code has {real}")
    elif kind == "scripts":
        project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
        written = {plain(row[0]) for row in rows}
        if written != set(project["scripts"]):
            fail(f"console scripts differ: {written ^ set(project['scripts'])}")
    elif kind == "pages":
        written = sorted(re.search(r"\(([^)]+)\)", row[0]).group(1) for row in rows)
        real = sorted(p.name for p in (ROOT / "docs").glob("*.md")
                      if p.name != "index.md")
        if written != real:
            fail(f"index pages differ: {set(written) ^ set(real)}")
    else:
        fail(f"unknown check {kind}")
    return len(rows)


def folders():
    return {d.name for d in LOCALE.iterdir() if d.is_dir()}


def has_cancel(name):
    return (LOCALE / name / "cancel.voc").is_file()


def check_languages(text, fail):
    """The language table and the two lists that follow it."""
    covered = set()
    rows = table_after(text, text.index("<!-- check: languages -->"))
    for language, folder, cancel in rows:
        spans = SPAN.findall(folder)
        if spans:
            used = spans[0]
            exact = not folder.startswith("none")
            if exact:
                covered.add(used)
            if used not in folders() or exact != (used == plain(language)):
                fail(f"{language}: folder {used} is wrong")
        elif plain(language) in folders():
            fail(f"{language}: the package has a folder")
        written = cancel == "yes"
        if written != (bool(spans) and has_cancel(spans[0])):
            fail(f"{language}: cancel.voc is not '{cancel}'")
    rest = folders() - covered
    for kind, wanted in (("othercancel", True), ("otherlocales", False)):
        start = text.index(f"<!-- check: {kind} -->")
        paragraph = text[start:].split("-->", 1)[1].strip().split("\n\n")[0]
        written = sorted(SPAN.findall(paragraph))
        real = sorted(n for n in rest if has_cancel(n) is wanted)
        if written != real:
            fail(f"{kind}: {set(written) ^ set(real)} differ")
    return len(rows)


def workshop_members():
    return {n.name for path in PACKAGE.rglob("*.py")
            for n in ast.walk(tree(path.relative_to(ROOT)))
            if isinstance(n, ast.FunctionDef)}


def check_block(code, members, fail):
    try:
        block = ast.parse(code)
    except SyntaxError as error:
        fail(f"a python block does not parse: {error}")
        return
    own = {n.name for n in ast.walk(block) if isinstance(n, ast.FunctionDef)}
    for node in ast.walk(block):
        if isinstance(node, ast.ImportFrom) and node.module.startswith("ovos_workshop"):
            base = ROOT / node.module.replace(".", "/")
            source = base / "__init__.py" if base.is_dir() else base.with_suffix(".py")
            if not source.is_file():
                fail(f"no module {node.module}")
                continue
            names = set()
            for item in tree(source.relative_to(ROOT)).body:
                if isinstance(item, (ast.ClassDef, ast.FunctionDef)):
                    names.add(item.name)
                elif isinstance(item, ast.ImportFrom):
                    names.update(a.asname or a.name for a in item.names)
            for alias in node.names:
                if alias.name not in names:
                    fail(f"{node.module} has no {alias.name}")
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and getattr(node.func.value, "id", "") == "self"
                and node.func.attr not in members | own):
            fail(f"no method self.{node.func.attr}")


def main():
    errors, tables, rows, blocks = [], 0, 0, 0
    members = workshop_members()
    for page in PAGES:
        text = page.read_text(encoding="utf-8")
        name = page.relative_to(ROOT)

        def fail(message, name=name):
            errors.append(f"{name}: {message}")

        for match in MARKER.finditer(text):
            kind, args = match.group(1), match.group(2).split()
            tables += 1
            if kind == "localecount":
                written = re.match(r"\d+", text[match.end():])
                if not written or int(written.group()) != len(folders()):
                    fail(f"the package has {len(folders())} locale folders")
            elif kind == "languages":
                rows += check_languages(text, fail)
            elif kind not in ("othercancel", "otherlocales"):
                rows += check_table(kind, args, text, match.end(), fail)
        for code in BLOCK.findall(text):
            blocks += 1
            check_block(code, members, fail)
    for error in errors:
        print(error)
    print(f"pages: {len(PAGES)}, checks: {tables}, table rows: {rows}, "
          f"python blocks: {blocks}, errors: {len(errors)}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
