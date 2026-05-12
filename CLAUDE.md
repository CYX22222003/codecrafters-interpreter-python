# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this project is

A tree-walk interpreter for the [Lox language](https://craftinginterpreters.com/the-lox-language.html), built as part of the [CodeCrafters "Build Your Own Interpreter" challenge](https://app.codecrafters.io/courses/interpreter/overview). It extends standard Lox with lambda expressions, ternary expressions, and built-in list operations.

## Running the interpreter

```bash
python -m app.main <command> <file.lox>
```

Commands:
- `tokenize` — lex and print tokens
- `parse` — parse and pretty-print the AST
- `evaluate` — evaluate a single expression and print the result
- `run` — execute a full Lox program

## Running tests

```bash
# All tests
python -m pytest tests/

# Single test
python -m pytest tests/test_samples.py::test_closures -v
```

The virtual environment is in `.venv/`. Activate with `.venv\Scripts\Activate.ps1` (PowerShell) or `.venv\Scripts\activate.bat` (CMD).

## Architecture

The pipeline is: **Scanner → Parser → Interpreter**, with no separate semantic analysis phase.

### Pipeline

1. **`app/lexer/scanner.py`** — `Scanner.scanTokens()` walks the source character by character, producing a `list[Token]`. Returns `(tokens, error_flag)`.

2. **`app/parser/parser.py`** — `Parser` is a recursive-descent parser. Two entry points:
   - `parseForEvaluate()` — parses a single expression (used by the `evaluate` command)
   - `parseForRun()` — parses a full list of statements (used by the `run` command)
   The parser constructs AST nodes directly from `app/syntax/statement.py`.

3. **`app/interpreter/interpreter.py`** — `Interpreter` calls `evaluateExpression(env)` on each top-level statement. The global built-in functions (`clock`, `list`, `append`, etc.) are loaded from `app/libraries/globals.py` into the root `Environment` at startup.

### Key design decisions

**AST nodes are also the evaluator.** Every node in `app/syntax/statement.py` implements `evaluateExpression(env)` directly — there is no separate visitor or evaluator class. Adding a new construct means adding a new `Statement`/`Expression` subclass with its own `evaluateExpression`.

**Environment is a linked chain of dicts.** `app/environment/environment.py` — each `Environment` holds a `values` dict and an `enclosing` pointer. `get` walks up the chain by name. `update` walks up to find the declaring scope. There is **no resolver pass**, so variable lookups are dynamic — a known limitation that causes incorrect scoping when a variable is declared after a closure that references the same name.

**`for` is desugared into `while`.** The parser converts `for (init; cond; incr) body` into `Block([init, While(cond, Block([body, incr]))])` — no dedicated `For` AST node.

**Lambda syntax.** `lambda(params) : expr` for an expression body, or `lambda(params) { ... }` for a block body. The colon is required for expression bodies.

### Non-standard extensions (beyond standard Lox)

| Feature | Syntax |
|---|---|
| Lambda | `lambda(x) : x * 2` |
| Ternary | `cond ? a : b` |
| Lists | `list(...)`, `indexAt`, `length`, `updateAt`, `append` |
| Type conversion | `toint(x)`, `tostr(x)` |
| Input | `scanin(prompt)` |

### Exit codes

- `65` — lexer or parse error
- `70` — runtime error

## Known limitations

### Closure scoping (no resolver pass)

Variable resolution is purely dynamic — `env.get(name)` name-walks the live environment chain at call time. This means a closure does not correctly freeze the scope it was defined in. If a new variable with the same name is declared in the same block *after* a function is defined, the function will incorrectly see the later binding on subsequent calls. The standard fix is a resolver pass that records each variable's scope depth statically before execution, so lookups use `getAt(depth, name)` instead of a name scan.

### Tree-walk interpreter performance

The interpreter evaluates the AST directly by recursing through Python method calls — one `evaluateExpression` call per AST node per execution. This has two consequences:

- **No optimisation opportunities.** There is no intermediate representation (bytecode, IR) that can be analysed or optimised before execution. Hot loops and deeply nested expressions pay the full Python call overhead on every iteration.
- **Python recursion limits.** Deeply recursive Lox programs hit Python's call stack. The entry point works around this with `sys.setrecursionlimit(1000000000)`, but that does not change the underlying cost — it just prevents early crashes.

For better performance the next step would be compiling to bytecode and running a stack-based VM (the approach taken in Part III of *Crafting Interpreters*).

### Limited data structure support

The only compound data structure is a list, exposed through a small set of global built-in functions (`list`, `indexAt`, `length`, `updateAt`, `append`). There is no native syntax for list literals, no map/dict type, no set, no string indexing or slicing, and no standard library beyond those handful of functions. Classes exist in the token set but are not implemented, so there is no user-defined object type either.
