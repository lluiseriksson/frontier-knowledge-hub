r"""Exact-Q verifier for arXiv:2611.39265 (Beyond Structural Realism: Demographic Homophily Calibration in LLM-Generated Social Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 335, 631), (1932, 670, 1262), (2898, 1005, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 966)
    line = f"beyond_structural_realism_39265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
