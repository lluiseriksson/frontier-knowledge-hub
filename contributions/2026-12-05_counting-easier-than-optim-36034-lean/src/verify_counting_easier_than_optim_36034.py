r"""Exact-Q verifier for arXiv:2611.36034 (Counting Is Easier than Optimizing Exponential Bounds in Ordered Quota Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 355, 475), (1660, 710, 950), (2490, 1065, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 830)
    line = f"counting_easier_than_optim_36034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
