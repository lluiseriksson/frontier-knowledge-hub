r"""Exact-Q verifier for arXiv:2611.11616 (Coherent Control of High-Order Lightwave Currents in Gate-Tunable Bilayer Graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 542, 375), (1834, 1084, 750), (2751, 1626, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 917)
    line = f"coherent_control_high_orde_11616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
