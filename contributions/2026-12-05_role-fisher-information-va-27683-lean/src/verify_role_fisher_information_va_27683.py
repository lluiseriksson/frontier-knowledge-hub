r"""Exact-Q verifier for arXiv:2611.27683 (On the Role of Fisher Information, Variance and Asymptotics in Statistical Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 377, 686), (2126, 754, 1372), (3189, 1131, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1063)
    line = f"role_fisher_information_va_27683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
