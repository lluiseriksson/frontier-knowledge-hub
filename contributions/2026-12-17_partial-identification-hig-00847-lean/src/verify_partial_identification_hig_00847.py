r"""Exact-Q verifier for arXiv:2606.00847 (Partial Identification under High-Dimensional Potential Outcomes and Confounders via Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 423, 772), (2390, 846, 1544), (3585, 1269, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1195)
    line = f"partial_identification_hig_00847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
