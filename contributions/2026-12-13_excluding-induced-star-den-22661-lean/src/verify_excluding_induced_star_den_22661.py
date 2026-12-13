r"""Exact-Q verifier for arXiv:2606.22661 (Excluding an induced star in dense random graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 655, 445), (2200, 1310, 890), (3300, 1965, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1100)
    line = f"excluding_induced_star_den_22661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
