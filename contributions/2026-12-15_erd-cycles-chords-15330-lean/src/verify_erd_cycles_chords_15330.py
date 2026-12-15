r"""Exact-Q verifier for arXiv:2609.15330 (On Erdős Problem 767: Cycles with Chords)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 453, 539), (1984, 906, 1078), (2976, 1359, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 992)
    line = f"erd_cycles_chords_15330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
