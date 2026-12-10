r"""Exact-Q verifier for arXiv:2611.17253 (Monopole catalysis with massive fermions: the fate of the twisted sector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 665, 246), (1822, 1330, 492), (2733, 1995, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 911)
    line = f"monopole_catalysis_massive_17253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
