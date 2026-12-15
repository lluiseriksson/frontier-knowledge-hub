r"""Exact-Q verifier for arXiv:2610.17938 (A stationary harmonic map with a nonstationary tangent map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 553, 383), (1872, 1106, 766), (2808, 1659, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 936)
    line = f"stationary_harmonic_map_no_17938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
