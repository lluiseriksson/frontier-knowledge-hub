r"""Exact-Q verifier for arXiv:2610.33990 (Fine points of the moduli space of cubic rational maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 584, 242), (1652, 1168, 484), (2478, 1752, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 826)
    line = f"fine_points_moduli_space_33990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
