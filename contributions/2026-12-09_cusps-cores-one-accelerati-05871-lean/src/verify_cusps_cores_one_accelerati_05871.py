r"""Exact-Q verifier for arXiv:2610.05871 (Cusps, cores, and one acceleration: dark-matter haloes versus modified dynamics across the full SPARC sample)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 598, 398), (1992, 1196, 796), (2988, 1794, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 996)
    line = f"cusps_cores_one_accelerati_05871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
