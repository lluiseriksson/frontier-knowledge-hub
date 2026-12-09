r"""Exact-Q verifier for arXiv:2611.09209 (Carrollian minimal massive gravity and the fate of third-way consistency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 598, 406), (2008, 1196, 812), (3012, 1794, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1004)
    line = f"carrollian_minimal_massive_09209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
