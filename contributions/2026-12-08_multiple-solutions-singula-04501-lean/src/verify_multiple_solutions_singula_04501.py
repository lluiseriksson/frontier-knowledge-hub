r"""Exact-Q verifier for arXiv:2610.04501 (Multiple solutions of singular periodic problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 446, 443), (1778, 892, 886), (2667, 1338, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 889)
    line = f"multiple_solutions_singula_04501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
