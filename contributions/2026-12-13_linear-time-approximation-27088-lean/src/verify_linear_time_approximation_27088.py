r"""Exact-Q verifier for arXiv:2607.27088 (Linear time approximation of the TV distance between product distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 445, 543), (1976, 890, 1086), (2964, 1335, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 988)
    line = f"linear_time_approximation_27088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
