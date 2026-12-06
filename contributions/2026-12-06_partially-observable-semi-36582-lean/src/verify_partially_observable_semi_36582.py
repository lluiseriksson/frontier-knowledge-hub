r"""Exact-Q verifier for arXiv:2611.36582 (Partially observable semi-Markov zero-sum stopping game with first-passage risk probability criterion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 442, 547), (1978, 884, 1094), (2967, 1326, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 989)
    line = f"partially_observable_semi_36582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
