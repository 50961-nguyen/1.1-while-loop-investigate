import re
import sys
import builtins
from io import StringIO

filename = "while_loop_investigate"


def run_program(inputs):
    """Helper: runs the student module with given inputs, returns printed output."""
    sys.modules.pop(filename, None)
    original_input = builtins.input
    original_stdout = sys.stdout
    sys.stdout = StringIO()
    builtins.input = lambda _: inputs.pop(0)
    try:
        __import__(filename)
        return sys.stdout.getvalue()
    finally:
        builtins.input = original_input
        sys.stdout = original_stdout
        sys.modules.pop(filename, None)


def test_header_comments():
    """Students should have a docstring with author, date, and description"""
    with open(f"{filename}.py", encoding="utf-8") as f:
        kids_code = f.read()

    docstring_match = re.search(r'^\s*"""(.*?)"""', kids_code, re.DOTALL)
    assert docstring_match is not None, "You must include a header docstring using triple quotes (\"\"\")"

    docstring = docstring_match.group(1)

    author_match = re.search(r'author\s*:\s*(.+)', docstring, re.IGNORECASE)
    assert author_match is not None, "Your header must include an 'author:' field"
    assert author_match.group(1).strip() != "", "Your 'author:' field must not be empty"

    date_match = re.search(r'date\s*:\s*(.+)', docstring, re.IGNORECASE)
    assert date_match is not None, "Your header must include a 'date:' field"
    assert date_match.group(1).strip() != "", "Your 'date:' field must not be empty"

    lines = [line.strip() for line in docstring.strip().splitlines()]
    description_lines = [
        line for line in lines
        if line
        and not re.match(r'author\s*:', line, re.IGNORECASE)
        and not re.match(r'date\s*:', line, re.IGNORECASE)
    ]
    assert len(description_lines) >= 1, "Your header must include a short description of the program"


def test_output():
    """Test all expected outputs are present"""
    inputs = ["longerthanten", "ALLUPPER", "10", "SECUREPASSWORD", "-5"]
    out = run_program(inputs)

    assert "Your long word is longerthanten" in out, "Make sure to copy/paste the prompts exactly"
    assert "Your uppercase word is: ALLUPPER" in out, "Make sure to copy/paste the prompts exactly"
    assert "<class 'int'>" in out, "Make sure the number is converted to int"
    assert "Your secure password has been set!" in out, "Make sure to copy/paste the prompts exactly"
    assert "Your negative number is -5" in out, "Make sure to copy/paste the prompts exactly"