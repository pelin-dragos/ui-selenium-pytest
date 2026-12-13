"""Masking of secrets before anything goes into an error message or a public report."""

import re

MASK = "***"

_PATTERNS = (
    (re.compile(r'("(?:password|access_token|token)"\s*:\s*)"[^"]*"', re.I), rf'\1"{MASK}"'),
    (re.compile(r"(bearer\s+)[^\s\"']+", re.I), rf"\1{MASK}"),
    (re.compile(r"eyJ[\w-]+\.eyJ[\w-]+\.[\w-]+"), MASK),  # a JSON Web Token
)


def mask(text: str) -> str:
    for pattern, replacement in _PATTERNS:
        text = pattern.sub(replacement, text)
    return text
