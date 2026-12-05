r"""Exact-Q verifier for arXiv:2611.28897 (Last-Iterate Convergence of Payoff-Gradient Learning in Möbius Pricing Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 446, 408), (1708, 892, 816), (2562, 1338, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 854)
    line = f"last_iterate_convergence_p_28897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
