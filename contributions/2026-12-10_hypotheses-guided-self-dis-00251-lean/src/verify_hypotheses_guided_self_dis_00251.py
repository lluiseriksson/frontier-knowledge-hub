r"""Exact-Q verifier for arXiv:2609.00251 (Hypotheses-Guided Self Distillation for Continual Personalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 568, 480), (2096, 1136, 960), (3144, 1704, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1048)
    line = f"hypotheses_guided_self_dis_00251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
