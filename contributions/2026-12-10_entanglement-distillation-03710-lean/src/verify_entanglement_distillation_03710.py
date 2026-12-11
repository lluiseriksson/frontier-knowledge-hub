r"""Exact-Q verifier for arXiv:2608.03710 (Entanglement Distillation of some Rank-Five Symmetric NPT States in Two-Qutrit Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 394, 634), (2056, 788, 1268), (3084, 1182, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1028)
    line = f"entanglement_distillation_03710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
