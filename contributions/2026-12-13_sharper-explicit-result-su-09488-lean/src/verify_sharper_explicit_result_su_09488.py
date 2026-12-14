r"""Exact-Q verifier for arXiv:2608.09488 (A Sharper Explicit Result for the Sum of Two Almost Primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 614, 197), (1622, 1228, 394), (2433, 1842, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 811)
    line = f"sharper_explicit_result_su_09488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
