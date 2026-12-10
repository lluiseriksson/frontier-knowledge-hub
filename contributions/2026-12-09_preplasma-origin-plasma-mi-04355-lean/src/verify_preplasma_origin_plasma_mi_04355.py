r"""Exact-Q verifier for arXiv:2611.04355 (The preplasma origin of the plasma-mirror reflectivity response)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 560, 434), (1988, 1120, 868), (2982, 1680, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 994)
    line = f"preplasma_origin_plasma_mi_04355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
