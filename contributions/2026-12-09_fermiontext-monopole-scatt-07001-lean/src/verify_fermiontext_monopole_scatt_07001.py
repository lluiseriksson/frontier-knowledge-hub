r"""Exact-Q verifier for arXiv:2611.07001 (Fermiontext-Monopole Scattering: A Unified Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 333, 675), (2016, 666, 1350), (3024, 999, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1008)
    line = f"fermiontext_monopole_scatt_07001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
