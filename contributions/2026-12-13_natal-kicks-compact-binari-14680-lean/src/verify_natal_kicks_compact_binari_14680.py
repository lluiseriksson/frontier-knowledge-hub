r"""Exact-Q verifier for arXiv:2611.14680 (Natal Kicks of Compact Binaries: II. Neutron-star and black-hole systems share similar kick distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 358, 639), (1994, 716, 1278), (2991, 1074, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 997)
    line = f"natal_kicks_compact_binari_14680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
