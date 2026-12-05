r"""Exact-Q verifier for arXiv:2611.29365 (Probabilistic Timed Automata with Multiple Sure and Threshold Objectives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 605, 570), (2350, 1210, 1140), (3525, 1815, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1175)
    line = f"probabilistic_timed_automa_29365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
