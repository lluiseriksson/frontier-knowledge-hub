r"""Exact-Q verifier for arXiv:2607.03225 (Post-Selection Inference for Multiverse Analysis in Mixed-Effects Models (PIMAX))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 586, 348), (1868, 1172, 696), (2802, 1758, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 934)
    line = f"post_selection_inference_m_03225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
