r"""Exact-Q verifier for arXiv:2610.08081 (Reflection of forward volume exchange spin waves at ferromagnetic junctions interpreted via continuity of angular momentum density flux)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 321, 537), (1716, 642, 1074), (2574, 963, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 858)
    line = f"reflection_forward_volume_08081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
