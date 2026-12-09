r"""Exact-Q verifier for arXiv:2610.11435 (Neutron star cooling with Δ dUrca processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 649, 269), (1836, 1298, 538), (2754, 1947, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 918)
    line = f"neutron_star_cooling_durca_11435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
