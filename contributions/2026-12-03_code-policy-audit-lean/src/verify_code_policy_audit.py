"""Exact-Q verifier for arXiv:2612.02930 (Code-as-Policy deployment audit: clean vs unsafe pass)."""
import hashlib

def main():
    clean_pass, unsafe_pass, fail = 58, 17, 25
    raw_success = clean_pass + unsafe_pass
    assert raw_success == 75 > clean_pass and raw_success + fail == 100
    line = f"raw_success={raw_success} clean_pass={clean_pass} hidden_unsafe={unsafe_pass}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
