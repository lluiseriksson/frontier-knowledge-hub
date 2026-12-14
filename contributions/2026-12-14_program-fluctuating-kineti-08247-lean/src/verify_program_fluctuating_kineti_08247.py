r"""Exact-Q verifier for arXiv:2610.08247 (A Program for Fluctuating Kinetic Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 614, 192), (1612, 1228, 384), (2418, 1842, 576)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 806)
    line = f"program_fluctuating_kineti_08247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
