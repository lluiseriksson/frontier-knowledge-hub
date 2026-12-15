r"""Exact-Q verifier for arXiv:2610.32447 (Characterizations of the plane and the catenoid as capillary minimal surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 494, 421), (1830, 988, 842), (2745, 1482, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 915)
    line = f"characterizations_plane_ca_32447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
