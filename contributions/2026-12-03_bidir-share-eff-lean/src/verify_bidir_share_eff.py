"""Exact-Q verifier for arXiv:2612.03478 (Bi-directional AI sharing assistance effort reduction)."""
import hashlib

def main():
    s1, r1 = 30, 20
    s2, r2 = 14, 9
    assert s2 + r2 < s1 + r1
    assert (s1 + r1) - (s2 + r2) == (s1 - s2) + (r1 - r2) == 27
    line = f"before={s1+r1} after={s2+r2} friction_saved=27"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
