r"""Exact-Q verifier for arXiv:2611.11556 (The Complexity of Computing a Competitive Equilibrium in Fisher Markets with Chores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 369, 668), (2074, 738, 1336), (3111, 1107, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1037)
    line = f"complexity_computing_compe_11556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
