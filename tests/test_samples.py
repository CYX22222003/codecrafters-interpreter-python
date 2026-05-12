import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
INTERPRETER = [sys.executable, "-m", "app.main", "run"]


def run(sample: str) -> str:
    result = subprocess.run(
        INTERPRETER + [str(ROOT / "samples" / sample)],
        capture_output=True,
        text=True,
        cwd=ROOT,
    )
    return result.stdout.strip()


def test_literals():
    assert run("01_literals.lox") == "\n".join([
        "42",
        "3.14",
        "hello, world",
        "true",
        "false",
        "nil",
    ])


def test_arithmetic():
    assert run("02_arithmetic.lox") == "\n".join([
        "3",
        "6",
        "21",
        "3.75",
        "20",
        "-2",
    ])


def test_strings():
    assert run("03_strings.lox") == "\n".join([
        "Hello, Lox!",
        "hahaha",
    ])


def test_variables():
    assert run("04_variables.lox") == "\n".join([
        "30",
        "15",
        "after",
    ])


def test_comparisons():
    assert run("05_comparisons.lox") == "\n".join([
        "true",
        "false",
        "true",
        "false",
        "true",
        "true",
        "true",
        "false",
    ])


def test_logical():
    assert run("06_logical.lox") == "\n".join([
        "false",
        "true",
        "false",
        "true",
        "true",
        "fallback",
        "first",
        "false",
        "also yes",
    ])


def test_if_else():
    assert run("07_if_else.lox") == "B"


def test_while_loop():
    assert run("08_while_loop.lox") == "\n".join([
        "15",
        "1",
        "2",
        "4",
        "8",
        "16",
    ])


def test_for_loop():
    assert run("09_for_loop.lox") == "\n".join([
        "0",
        "1",
        "2",
        "3",
        "4",
        "720",
    ])


def test_functions():
    assert run("10_functions.lox") == "\n".join([
        "49",
        "7",
        "25",
        "Hi, world!",
    ])


def test_closures():
    assert run("11_closures.lox") == "\n".join([
        "1",
        "2",
        "3",
        "1",
        "1",
        "2",
    ])


def test_recursion():
    assert run("12_recursion.lox") == "\n".join([
        "0",
        "1",
        "1",
        "2",
        "3",
        "5",
        "8",
        "13",
        "3628800",
    ])


def test_lambda():
    assert run("13_lambda.lox") == "\n".join([
        "10",
        "42",
        "81",
        "hello!",
        "-7",
        "3",
    ])


def test_ternary():
    assert run("14_ternary.lox") == "\n".join([
        "big",
        "small",
        "B",
        "42",
        "7",
    ])


def test_lists():
    assert run("15_lists.lox") == "\n".join([
        "5",
        "10",
        "50",
        "99",
        "6",
        "60",
        "10",
        "20",
        "99",
        "40",
        "50",
        "60",
    ])
