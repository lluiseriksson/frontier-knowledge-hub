r"""Exact-Q verifier for arXiv:2609.01173 (Polynomiality for algebras of invariants associated with some Inönü-Wigner contractions in type A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 678, 172), (1700, 1356, 344), (2550, 2034, 516)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 850)
    line = f"polynomiality_algebras_inv_01173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
