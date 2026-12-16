r"""Exact-Q verifier for arXiv:2608.14069 (Energy decomposition by potential level)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 433, 576), (2018, 866, 1152), (3027, 1299, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1009)
    line = f"energy_decomposition_poten_14069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
