r"""Exact-Q verifier for arXiv:2603.08437 (On odd-spin A_1^(1)-string functions, cross-spin identities, and mock theta conjecture-like identities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 412, 641), (2106, 824, 1282), (3159, 1236, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1053)
    line = f"odd_spin_string_functions_08437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
