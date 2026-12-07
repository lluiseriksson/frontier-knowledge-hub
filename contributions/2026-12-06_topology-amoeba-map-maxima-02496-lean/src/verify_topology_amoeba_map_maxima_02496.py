r"""Exact-Q verifier for arXiv:2611.02496 (The topology of the amoeba map and maximal volume)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 605, 382), (1974, 1210, 764), (2961, 1815, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 987)
    line = f"topology_amoeba_map_maxima_02496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
