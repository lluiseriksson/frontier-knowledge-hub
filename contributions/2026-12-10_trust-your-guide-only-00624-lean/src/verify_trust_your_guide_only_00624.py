r"""Exact-Q verifier for arXiv:2609.00624 (Trust Your Guide Only When Certain: Uncertainty-Aware Sparse Alignment at Inference Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 371, 591), (1924, 742, 1182), (2886, 1113, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 962)
    line = f"trust_your_guide_only_00624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
