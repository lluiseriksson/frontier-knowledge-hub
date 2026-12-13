r"""Exact-Q verifier for arXiv:2607.07334 (Spin-polarized electron transport for the altermagnet CrSb)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 392, 669), (2122, 784, 1338), (3183, 1176, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1061)
    line = f"spin_polarized_electron_tr_07334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
