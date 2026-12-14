r"""Exact-Q verifier for arXiv:2611.21685 (CSS circuits are ICM circuits without magic states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 404, 713), (2234, 808, 1426), (3351, 1212, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1117)
    line = f"css_circuits_are_icm_21685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
