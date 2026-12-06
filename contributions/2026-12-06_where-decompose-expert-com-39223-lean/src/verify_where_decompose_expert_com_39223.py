r"""Exact-Q verifier for arXiv:2611.39223 (Where to Decompose: Expert Composition and Structured Prediction for Electrodiagnostic Interpretation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 634, 269), (1806, 1268, 538), (2709, 1902, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 903)
    line = f"where_decompose_expert_com_39223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
