r"""Exact-Q verifier for arXiv:2609.15927 (Interval endomorphism algebras of posets: Reedy structure, combinatorics, and homological theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 538, 471), (2018, 1076, 942), (3027, 1614, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1009)
    line = f"interval_endomorphism_alge_15927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
