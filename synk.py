# Intentionally vulnerable code for testing Snyk + Codacy

import hashlib
import subprocess

password = "12345"          # ❌ Hardcoded password (secret in code)

def hash_pass(p):
    return hashlib.md5(p.encode()).hexdigest()   # ❌ Weak hashing (MD5)

def run_cmd(cmd):
    subprocess.run(cmd, shell=True)              # ❌ Command injection risk

# run vulnerable functions
print(hash_pass(password))
run_cmd("echo hacked")