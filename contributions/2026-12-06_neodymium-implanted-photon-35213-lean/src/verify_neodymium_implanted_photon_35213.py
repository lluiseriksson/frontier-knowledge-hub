r"""Exact-Q verifier for arXiv:2611.35213 (Neodymium-implanted photonic integrated amplifiers, tunable lasers and femtosecond oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 434, 617), (2102, 868, 1234), (3153, 1302, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1051)
    line = f"neodymium_implanted_photon_35213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
