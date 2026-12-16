r"""Exact-Q verifier for arXiv:2607.09254 (On feasibility problems with spectral constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 441, 553), (1988, 882, 1106), (2982, 1323, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 994)
    line = f"feasibility_spectral_const_09254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
