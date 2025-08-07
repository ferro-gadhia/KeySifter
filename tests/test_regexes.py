import os
import sys
import re

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from scanners import secrets_scanner 

def test_aws_key():
    line = 'aws_key = "AKIA1234567890ABCD12"'
    matches = secrets_scanner.match_line(line, 0, "testfile")
    assert any(m["type"] == "AWS Access Key" for m in matches)

def test_jwt():
    line = 'token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.payload.sig"'
    matches = secrets_scanner.match_line(line, 0, "testfile")
    assert any(m["type"] == "JWT" for m in matches)
