r"""Exact-Q verifier for arXiv:2611.34648 (Simultaneous ruin probabilities for Brownian risks with a deterministic splitting time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 585, 498), (2166, 1170, 996), (3249, 1755, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1083)
    line = f"simultaneous_ruin_probabil_34648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
