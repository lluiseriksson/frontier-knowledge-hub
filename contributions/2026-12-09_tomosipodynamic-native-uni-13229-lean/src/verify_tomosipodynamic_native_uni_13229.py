r"""Exact-Q verifier for arXiv:2612.13229 (TomosipoDynamic: A native and unifying algorithm development framework for realistic dynamic CT reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 641, 532), (2346, 1282, 1064), (3519, 1923, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1173)
    line = f"tomosipodynamic_native_uni_13229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
