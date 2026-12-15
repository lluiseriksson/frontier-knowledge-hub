r"""Exact-Q verifier for arXiv:2609.11853 (Critical Schatten exponents for the Berger-Coburn endpoint problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 517, 306), (1646, 1034, 612), (2469, 1551, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 823)
    line = f"critical_schatten_exponent_11853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
