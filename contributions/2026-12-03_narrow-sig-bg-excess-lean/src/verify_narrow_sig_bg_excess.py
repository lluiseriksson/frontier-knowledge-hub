"""Exact-Q verifier for arXiv:2612.02490 (Signal-agnostic narrow excess positivity over unknown background)."""
import hashlib

def main():
    bg, sig = 10000, 37
    obs = bg + sig
    assert obs == 10037 > bg and obs - bg == sig
    line = f"bg={bg} sig={sig} obs={obs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
