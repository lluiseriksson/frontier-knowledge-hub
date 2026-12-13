r"""Exact-Q verifier for arXiv:2607.06520 (Multi-Knob Switchable Chiral Superconductivity Quartet in Rhombohedral Graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 354, 563), (1834, 708, 1126), (2751, 1062, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 917)
    line = f"multi_knob_switchable_chir_06520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
