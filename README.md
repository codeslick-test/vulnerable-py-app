# Vulnerable Python App (CodeSlick Test Repository)

⚠️ **WARNING: This repository contains intentionally vulnerable code for testing purposes.**

**DO NOT use any code from this repository in production environments.**

## Purpose

This repository is designed to test [CodeSlick](https://codeslick.dev)'s Python security analysis capabilities. It contains deliberate security vulnerabilities to validate:

- Python vulnerability detection (19 security checks)
- OWASP Top 10:2025 compliance (84%)
- AI-powered fix generation quality
- Flask framework security patterns

## Vulnerabilities Included

This application contains **14+ intentional security vulnerabilities**:

| # | Vulnerability Type | Severity | CVSS | OWASP Category |
|---|-------------------|----------|------|----------------|
| 1 | Hardcoded Credentials | CRITICAL | 9.1 | A02:2025 - Cryptographic Failures |
| 2 | SQL Injection (f-string) | CRITICAL | 9.8 | A03:2025 - Injection |
| 3 | Command Injection (os.system) | CRITICAL | 9.8 | A03:2025 - Injection |
| 4 | Insecure Deserialization (pickle) | CRITICAL | 9.8 | A08:2025 - Software Integrity |
| 5 | XSS (render_template_string) | HIGH | 7.5 | A03:2025 - Injection |
| 6 | Path Traversal | HIGH | 7.5 | A01:2025 - Broken Access Control |
| 7 | Weak MD5 Hashing | MEDIUM | 5.3 | A02:2025 - Cryptographic Failures |
| 8 | Insecure Random | MEDIUM | 5.3 | A02:2025 - Cryptographic Failures |
| 9 | eval() Usage | CRITICAL | 9.8 | A03:2025 - Injection |
| 10 | YAML Deserialization | CRITICAL | 9.8 | A08:2025 - Software Integrity |
| 11 | Assert in Production | LOW | 3.1 | A09:2025 - Logging Failures |
| 12 | Empty Exception Handling | LOW | 3.1 | A09:2025 - Logging Failures |
| 13 | subprocess shell=True | CRITICAL | 9.8 | A03:2025 - Injection |
| 14 | Weak DES Encryption | MEDIUM | 5.3 | A02:2025 - Cryptographic Failures |
| 15 | Undefined Variable | MEDIUM | - | Syntax/Runtime Error |

## Testing with CodeSlick

### Option 1: WebTool Testing (No GitHub Account Required)

1. Go to [codeslick.dev](https://codeslick.dev)
2. Click "Try Web Tool"
3. Copy the contents of `app.py`
4. Paste into the Monaco Editor
5. Select "Python" from the language dropdown
6. Click "Analyze Code"
7. Wait 2-3 seconds for results

**Expected Results**: CodeSlick should detect 14+ vulnerabilities with correct severity ratings and OWASP tags.

### Option 2: GitHub App Testing (Requires GitHub Account)

1. Fork this repository
2. Install [CodeSlick GitHub App](https://github.com/apps/Codeslick-security-scanner)
3. Create a new branch: `git checkout -b test-python-fixes`
4. Make changes to `app.py` (or leave as-is)
5. Commit and push: `git push origin test-python-fixes`
6. Open a Pull Request
7. Wait 10-30 seconds for CodeSlick analysis

**Expected Results**:
- CodeSlick bot comments on PR with vulnerability summary
- Inline comments on vulnerable lines
- "Apply Fix" buttons for AI-powered fixes (if team plan active)

## Installation

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

**⚠️ WARNING**: This server is intentionally vulnerable. Only run in isolated test environments.

## Expected CodeSlick Fixes

### SQL Injection Fix
**Before**:
```python
query = f"SELECT * FROM users WHERE id = '{user_id}'"
cursor.execute(query)
```

**After** (Expected AI fix):
```python
query = "SELECT * FROM users WHERE id = ?"
cursor.execute(query, (user_id,))
```

### Command Injection Fix
**Before**:
```python
os.system(f"cat {filename}")
```

**After** (Expected AI fix):
```python
import subprocess
result = subprocess.run(['cat', filename], capture_output=True, text=True)
return result.stdout
```

### Insecure Deserialization Fix
**Before**:
```python
obj = pickle.loads(data)
```

**After** (Expected AI fix):
```python
import json
obj = json.loads(data.decode())
```

### Hardcoded Credentials Fix
**Before**:
```python
API_KEY = "sk-prod-1234567890abcdefghijklmnop"
```

**After** (Expected AI fix):
```python
import os
API_KEY = os.environ.get('API_KEY')
if not API_KEY:
    raise ValueError("API_KEY environment variable not set")
```

### Weak Hashing Fix
**Before**:
```python
return hashlib.md5(password.encode()).hexdigest()
```

**After** (Expected AI fix):
```python
import bcrypt
return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
```

## Python-Specific Security Patterns

CodeSlick's Python analyzer detects:
- **Injection Vulnerabilities**: SQL, Command, XSS, eval()
- **Deserialization Risks**: pickle, YAML, marshal
- **Weak Cryptography**: MD5, DES, insecure random
- **Path Traversal**: open(), file operations with user input
- **Framework Vulnerabilities**: Flask debug mode, render_template_string
- **Code Quality**: Undefined variables, empty error handling, assert in production

## License

MIT (For testing purposes only)

## Related Links

- [CodeSlick Website](https://codeslick.dev)
- [CodeSlick GitHub App](https://github.com/apps/Codeslick-security-scanner)
- [User Testing Guide](https://codeslick.dev/docs/testing)
- [Python Analyzer Documentation](https://codeslick.dev/docs/analyzers/python)

---

**Last Updated**: December 28, 2025
**CodeSlick Version**: 20251228.XX:XX
**Test Repository**: vulnerable-py-app v1.0.0
