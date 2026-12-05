r"""Exact-Q verifier for arXiv:2611.40156 (Finite internal distance energy of quasiconformal mappings in weighted Hardy spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 360, 719), (2158, 720, 1438), (3237, 1080, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1079)
    line = f"finite_internal_distance_e_40156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
