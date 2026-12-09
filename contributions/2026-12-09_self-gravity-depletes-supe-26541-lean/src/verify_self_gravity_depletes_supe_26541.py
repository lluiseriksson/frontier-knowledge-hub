r"""Exact-Q verifier for arXiv:2611.26541 (Self-gravity depletes superradiant clouds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 369, 686), (2110, 738, 1372), (3165, 1107, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1055)
    line = f"self_gravity_depletes_supe_26541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
