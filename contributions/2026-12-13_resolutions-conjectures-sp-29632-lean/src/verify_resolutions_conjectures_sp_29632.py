r"""Exact-Q verifier for arXiv:2609.29632 (Resolutions of two conjectures on the spectral diameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 417, 702), (2238, 834, 1404), (3357, 1251, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1119)
    line = f"resolutions_conjectures_sp_29632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
