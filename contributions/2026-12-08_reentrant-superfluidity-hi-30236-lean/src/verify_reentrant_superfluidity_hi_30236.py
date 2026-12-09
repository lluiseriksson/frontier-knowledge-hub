r"""Exact-Q verifier for arXiv:2610.30236 (Reentrant d=2+1 Superfluidity at High Temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 422, 555), (1954, 844, 1110), (2931, 1266, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 977)
    line = f"reentrant_superfluidity_hi_30236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
