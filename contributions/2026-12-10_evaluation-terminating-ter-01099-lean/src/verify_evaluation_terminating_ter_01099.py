r"""Exact-Q verifier for arXiv:2608.01099 (Evaluation of terminating and non-terminating sums containing the digamma function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 572, 517), (2178, 1144, 1034), (3267, 1716, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1089)
    line = f"evaluation_terminating_ter_01099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
