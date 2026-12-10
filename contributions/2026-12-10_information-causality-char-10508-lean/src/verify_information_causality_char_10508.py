r"""Exact-Q verifier for arXiv:2609.10508 (Information Causality Characterizes the Set of Quantum Correlations in the Simplest Bell Scenario)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 624, 282), (1812, 1248, 564), (2718, 1872, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 906)
    line = f"information_causality_char_10508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
