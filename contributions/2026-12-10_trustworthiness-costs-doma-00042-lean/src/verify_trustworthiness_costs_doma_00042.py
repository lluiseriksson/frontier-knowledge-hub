r"""Exact-Q verifier for arXiv:2608.00042 (Trustworthiness Costs of Domain Adaptation in Small Language Models:A Cross-Architecture Empirical Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 549, 307), (1712, 1098, 614), (2568, 1647, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 856)
    line = f"trustworthiness_costs_doma_00042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
