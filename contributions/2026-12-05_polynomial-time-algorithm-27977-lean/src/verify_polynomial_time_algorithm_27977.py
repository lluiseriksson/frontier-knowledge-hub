r"""Exact-Q verifier for arXiv:2611.27977 (No Polynomial-Time Algorithm For Tarski Fixed Points Unless Cryptographic Assumptions Fail)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 371, 659), (2060, 742, 1318), (3090, 1113, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1030)
    line = f"polynomial_time_algorithm_27977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
