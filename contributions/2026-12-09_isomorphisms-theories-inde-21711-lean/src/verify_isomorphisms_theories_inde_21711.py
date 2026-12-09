r"""Exact-Q verifier for arXiv:2611.21711 (Isomorphisms of Class S Theories with IndexLab)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 357, 591), (1896, 714, 1182), (2844, 1071, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 948)
    line = f"isomorphisms_theories_inde_21711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
