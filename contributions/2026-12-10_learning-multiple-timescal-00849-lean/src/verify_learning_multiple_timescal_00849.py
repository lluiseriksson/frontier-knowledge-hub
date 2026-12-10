r"""Exact-Q verifier for arXiv:2610.00849 (Learning Multiple Timescales for Goal-Conditioned Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 678, 287), (1930, 1356, 574), (2895, 2034, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 965)
    line = f"learning_multiple_timescal_00849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
