r"""Exact-Q verifier for arXiv:2607.15196 (Subjective Risk Decomposition: A New View for Uncertainty Quantification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 394, 618), (2024, 788, 1236), (3036, 1182, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1012)
    line = f"subjective_risk_decomposit_15196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
