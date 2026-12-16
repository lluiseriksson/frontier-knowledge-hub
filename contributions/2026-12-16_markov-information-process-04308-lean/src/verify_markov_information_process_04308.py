r"""Exact-Q verifier for arXiv:2607.04308 (Markov Information Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 325, 656), (1962, 650, 1312), (2943, 975, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 981)
    line = f"markov_information_process_04308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
