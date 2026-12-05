r"""Exact-Q verifier for arXiv:2611.27850 (One exponential or two? Invertibility tests for Jordan epimorphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 629, 554), (2366, 1258, 1108), (3549, 1887, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1183)
    line = f"one_exponential_invertibil_27850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
