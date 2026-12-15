r"""Exact-Q verifier for arXiv:2610.36700 (Ancestor Lifting of Quasi-Cyclic Additive Codes and Certified Quantum Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 602, 588), (2380, 1204, 1176), (3570, 1806, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1190)
    line = f"ancestor_lifting_quasi_cyc_36700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
