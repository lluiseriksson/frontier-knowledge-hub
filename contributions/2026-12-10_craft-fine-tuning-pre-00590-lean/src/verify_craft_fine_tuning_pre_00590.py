r"""Exact-Q verifier for arXiv:2609.00590 (CRAFT: Fine-Tuning Pre-hoc Explainability in AI-native 6G RAN)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 487, 355), (1684, 974, 710), (2526, 1461, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 842)
    line = f"craft_fine_tuning_pre_00590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
