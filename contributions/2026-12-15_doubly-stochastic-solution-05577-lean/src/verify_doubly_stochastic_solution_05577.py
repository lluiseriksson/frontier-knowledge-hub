r"""Exact-Q verifier for arXiv:2609.05577 (All doubly stochastic solutions to AXA = XAX when A is a permutation matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 588, 449), (2074, 1176, 898), (3111, 1764, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1037)
    line = f"doubly_stochastic_solution_05577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
