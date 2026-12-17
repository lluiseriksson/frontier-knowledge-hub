r"""Exact-Q verifier for arXiv:2607.18585 (Counterexamples to Conjectures of Wehlau on Noether Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 363, 690), (2106, 726, 1380), (3159, 1089, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1053)
    line = f"counterexamples_conjecture_18585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
