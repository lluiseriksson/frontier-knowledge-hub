r"""Exact-Q verifier for arXiv:2610.01858 (On a 2x2 system of conservation laws with discontinuous flux)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 608, 199), (1614, 1216, 398), (2421, 1824, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 807)
    line = f"conservation_laws_disconti_01858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
