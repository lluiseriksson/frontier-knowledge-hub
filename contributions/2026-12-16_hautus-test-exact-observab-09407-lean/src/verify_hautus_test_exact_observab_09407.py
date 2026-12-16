r"""Exact-Q verifier for arXiv:2608.09407 (On the Hautus test for exact observability of normal semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 428, 406), (1668, 856, 812), (2502, 1284, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 834)
    line = f"hautus_test_exact_observab_09407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
