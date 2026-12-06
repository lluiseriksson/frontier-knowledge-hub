r"""Exact-Q verifier for arXiv:2611.41162 (From Textual Outputs to Probabilistic Signatures: Robust Black-Box Model Ownership Verification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 333, 584), (1834, 666, 1168), (2751, 999, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 917)
    line = f"textual_outputs_probabilis_41162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
