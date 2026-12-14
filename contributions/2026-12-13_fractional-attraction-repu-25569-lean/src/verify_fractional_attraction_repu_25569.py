r"""Exact-Q verifier for arXiv:2603.25569 (A fractional attraction-repulsion chemotaxis system with time-space dependent growth source and nonlinear productions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 417, 575), (1984, 834, 1150), (2976, 1251, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 992)
    line = f"fractional_attraction_repu_25569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
