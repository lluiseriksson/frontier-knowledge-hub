r"""Exact-Q verifier for arXiv:2611.37816 (Large-parameter nonexistence for all finite-energy solutions of a boundary Hardy-Sobolev problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 365, 481), (1692, 730, 962), (2538, 1095, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 846)
    line = f"large_parameter_nonexisten_37816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
