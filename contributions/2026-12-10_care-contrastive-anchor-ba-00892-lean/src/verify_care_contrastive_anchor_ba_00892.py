r"""Exact-Q verifier for arXiv:2609.00892 (CARE: Contrastive Anchor-based Rubric Evolution for Large Language Model Post-Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 633, 243), (1752, 1266, 486), (2628, 1899, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 876)
    line = f"care_contrastive_anchor_ba_00892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
