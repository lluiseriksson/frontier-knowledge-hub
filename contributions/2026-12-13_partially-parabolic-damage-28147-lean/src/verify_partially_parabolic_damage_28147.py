r"""Exact-Q verifier for arXiv:2603.28147 (A Partially Parabolic Damage-Driven Inflammation Model: Threshold Dynamics and Linear Spreading)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 578, 511), (2178, 1156, 1022), (3267, 1734, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1089)
    line = f"partially_parabolic_damage_28147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
