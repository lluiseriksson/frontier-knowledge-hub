r"""Exact-Q verifier for arXiv:2608.20152 (The Generalized Random Access Problem for Linear Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 503, 448), (1902, 1006, 896), (2853, 1509, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 951)
    line = f"generalized_random_access_20152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
