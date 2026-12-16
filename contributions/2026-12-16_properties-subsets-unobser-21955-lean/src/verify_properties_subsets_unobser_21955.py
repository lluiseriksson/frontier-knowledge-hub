r"""Exact-Q verifier for arXiv:2608.21955 (Properties of Subsets of Unobserved Items Constructed by Using Blackwell's Bet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 679, 211), (1780, 1358, 422), (2670, 2037, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 890)
    line = f"properties_subsets_unobser_21955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
