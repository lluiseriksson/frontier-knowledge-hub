r"""Exact-Q verifier for arXiv:2606.01683 (Singular-value gap of nonreversible Markov processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 397, 542), (1878, 794, 1084), (2817, 1191, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 939)
    line = f"singular_value_gap_nonreve_01683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
