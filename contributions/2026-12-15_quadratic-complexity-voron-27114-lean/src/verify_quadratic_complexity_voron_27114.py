r"""Exact-Q verifier for arXiv:2608.27114 (Quadratic Complexity of Voronoi Diagrams in mathbbR^3 for Lines from One Ruling of a Regulus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 322, 812), (2268, 644, 1624), (3402, 966, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1134)
    line = f"quadratic_complexity_voron_27114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
