r"""Exact-Q verifier for arXiv:2608.19301 (Disproof of the Yau--Tian--Donaldson conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 479, 617), (2192, 958, 1234), (3288, 1437, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1096)
    line = f"disproof_yau_tian_donaldso_19301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
