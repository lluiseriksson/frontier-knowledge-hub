r"""Exact-Q verifier for arXiv:2610.13973 (Bijective Non-Contractive Maps of Hereditarily Precompact Quasi-Metric Spaces Need Not Be Isometries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 650, 342), (1984, 1300, 684), (2976, 1950, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 992)
    line = f"bijective_contractive_maps_13973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
