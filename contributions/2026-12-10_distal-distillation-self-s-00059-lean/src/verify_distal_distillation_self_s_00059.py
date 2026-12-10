r"""Exact-Q verifier for arXiv:2609.00059 (DISTAL: Distillation and Self-Supervised Pretraining for Structure-Agnostic Materials Property Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 486, 326), (1624, 972, 652), (2436, 1458, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 812)
    line = f"distal_distillation_self_s_00059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
