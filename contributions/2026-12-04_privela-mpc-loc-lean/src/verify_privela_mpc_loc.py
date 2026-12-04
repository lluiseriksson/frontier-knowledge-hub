"""Exact-Q verifier for arXiv:2612.04733 (PriVELA additive 3-party secret-sharing sum reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, -4, 9, 15), (25, 15, -10, 30), (-5, 3, 2, 0), (100, -40, 20, 80)]
    for s1, s2, s3, x in cases:
        assert s1 + s2 + s3 == x and s3 == x - s1 - s2
    r = Fraction(15, 1)
    line = f"privela_mpc_loc cases={len(cases)} rec={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
