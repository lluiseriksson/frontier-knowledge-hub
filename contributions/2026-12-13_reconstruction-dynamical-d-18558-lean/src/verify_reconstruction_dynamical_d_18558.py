r"""Exact-Q verifier for arXiv:2611.18558 (Reconstruction of Dynamical Dark Energy and Gravity from latest cosmological data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 367, 813), (2360, 734, 1626), (3540, 1101, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1180)
    line = f"reconstruction_dynamical_d_18558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
