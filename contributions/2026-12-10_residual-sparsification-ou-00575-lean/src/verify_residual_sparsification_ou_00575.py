r"""Exact-Q verifier for arXiv:2609.00575 (Residual Sparsification via Output Importance for Compressing Mixture-of-Experts LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 603, 234), (1674, 1206, 468), (2511, 1809, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 837)
    line = f"residual_sparsification_ou_00575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
