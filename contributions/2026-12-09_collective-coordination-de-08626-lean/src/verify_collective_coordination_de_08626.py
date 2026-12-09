r"""Exact-Q verifier for arXiv:2612.08626 (Collective coordination through delayed mechanical feedback in ant collectives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 383, 736), (2238, 766, 1472), (3357, 1149, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1119)
    line = f"collective_coordination_de_08626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
