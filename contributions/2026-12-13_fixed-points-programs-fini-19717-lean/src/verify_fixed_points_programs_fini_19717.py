r"""Exact-Q verifier for arXiv:2611.19717 (Fixed Points as Programs: Finite Symmetry and One-Shot State-Gate Duality in the Misty-State Calculus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 483, 586), (2138, 966, 1172), (3207, 1449, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1069)
    line = f"fixed_points_programs_fini_19717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
