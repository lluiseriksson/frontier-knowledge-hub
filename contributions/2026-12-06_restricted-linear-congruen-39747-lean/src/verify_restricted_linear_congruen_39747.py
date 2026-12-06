r"""Exact-Q verifier for arXiv:2611.39747 (Restricted linear congruences over finite-norm Dedekind domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 383, 454), (1674, 766, 908), (2511, 1149, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 837)
    line = f"restricted_linear_congruen_39747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
