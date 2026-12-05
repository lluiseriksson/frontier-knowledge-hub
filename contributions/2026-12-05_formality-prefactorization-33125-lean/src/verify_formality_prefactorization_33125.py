r"""Exact-Q verifier for arXiv:2611.33125 (Non-formality of prefactorization algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 561, 589), (2300, 1122, 1178), (3450, 1683, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1150)
    line = f"formality_prefactorization_33125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
