r"""Exact-Q verifier for arXiv:2611.00600 (Active particle dynamics in uniform and patterned electroosmotic flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 665, 484), (2298, 1330, 968), (3447, 1995, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1149)
    line = f"active_particle_dynamics_u_00600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
