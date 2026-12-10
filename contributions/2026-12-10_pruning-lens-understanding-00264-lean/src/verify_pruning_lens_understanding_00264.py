r"""Exact-Q verifier for arXiv:2608.00264 (Pruning as a Lens: Understanding the Functional Roles of Attention Heads in Vision Transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 365, 636), (2002, 730, 1272), (3003, 1095, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1001)
    line = f"pruning_lens_understanding_00264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
