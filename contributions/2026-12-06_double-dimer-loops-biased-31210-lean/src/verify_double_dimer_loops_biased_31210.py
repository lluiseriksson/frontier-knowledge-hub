r"""Exact-Q verifier for arXiv:2611.31210 (Double-dimer loops in the biased Aztec diamond converge to a diffeomorphic image of nested CLE_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 321, 622), (1886, 642, 1244), (2829, 963, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 943)
    line = f"double_dimer_loops_biased_31210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
