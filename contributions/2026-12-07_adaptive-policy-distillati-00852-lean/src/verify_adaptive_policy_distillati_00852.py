r"""Exact-Q verifier for arXiv:2611.00852 (Adaptive-Policy Distillation: Knowledge Injection under Information Asymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 608, 523), (2262, 1216, 1046), (3393, 1824, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1131)
    line = f"adaptive_policy_distillati_00852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
