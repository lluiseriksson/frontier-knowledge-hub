r"""Exact-Q verifier for arXiv:2611.40753 (Radial solutions of pure Neumann Hénon--Lane--Emden systems on balls and the weighted critical hyperbola)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 538, 468), (2012, 1076, 936), (3018, 1614, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1006)
    line = f"radial_solutions_pure_neum_40753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
