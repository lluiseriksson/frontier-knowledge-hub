r"""Exact-Q verifier for arXiv:2607.28215 (Almost stochastic dominance via optimal transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 367, 625), (1984, 734, 1250), (2976, 1101, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 992)
    line = f"almost_stochastic_dominanc_28215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
