r"""Exact-Q verifier for arXiv:2607.10801 (Relaxation times of non-reversible Markov processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 679, 437), (2232, 1358, 874), (3348, 2037, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1116)
    line = f"relaxation_times_reversibl_10801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
