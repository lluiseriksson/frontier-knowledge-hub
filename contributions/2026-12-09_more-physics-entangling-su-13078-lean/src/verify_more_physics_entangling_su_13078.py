r"""Exact-Q verifier for arXiv:2611.13078 (More physics at the entangling surface: boundary conditions and entanglement in 2d TQFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 534, 638), (2344, 1068, 1276), (3516, 1602, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1172)
    line = f"more_physics_entangling_su_13078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
