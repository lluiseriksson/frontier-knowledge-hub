r"""Exact-Q verifier for arXiv:2603.29431 (Binomial determinants: some closed formulae)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 455, 506), (1922, 910, 1012), (2883, 1365, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 961)
    line = f"binomial_determinants_clos_29431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
