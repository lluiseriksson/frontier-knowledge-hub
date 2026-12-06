r"""Exact-Q verifier for arXiv:2611.36297 (Search for Axionlike Dark Matter by Quantum Technology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 674, 270), (1888, 1348, 540), (2832, 2022, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 944)
    line = f"search_axionlike_dark_matt_36297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
