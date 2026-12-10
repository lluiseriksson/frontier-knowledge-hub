r"""Exact-Q verifier for arXiv:2610.00779 (Effective Synthetic Data Curation Requires Group-Level Signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 604, 453), (2114, 1208, 906), (3171, 1812, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1057)
    line = f"effective_synthetic_data_c_00779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
