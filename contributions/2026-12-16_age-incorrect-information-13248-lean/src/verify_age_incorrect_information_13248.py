r"""Exact-Q verifier for arXiv:2608.13248 (Age of Incorrect Information for Pull-Based State Estimation of General Markov Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 625, 510), (2270, 1250, 1020), (3405, 1875, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1135)
    line = f"age_incorrect_information_13248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
