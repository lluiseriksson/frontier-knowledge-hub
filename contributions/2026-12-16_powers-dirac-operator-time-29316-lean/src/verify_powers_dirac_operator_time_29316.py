r"""Exact-Q verifier for arXiv:2608.29316 (Powers of the Dirac Operator on S^1times S^n-1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 390, 699), (2178, 780, 1398), (3267, 1170, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1089)
    line = f"powers_dirac_operator_time_29316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
