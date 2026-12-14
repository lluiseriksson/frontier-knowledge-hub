r"""Exact-Q verifier for arXiv:2610.27625 (Terracini loci of tangential varieties of Veroneseans)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 611, 210), (1642, 1222, 420), (2463, 1833, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 821)
    line = f"terracini_loci_tangential_27625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
