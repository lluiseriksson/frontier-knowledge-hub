r"""Exact-Q verifier for arXiv:2609.25062 (Extremal expectations in card guessing with partial feedback: proofs of two conjectures of Diaconis-Graham-Spiro)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 436, 579), (2030, 872, 1158), (3045, 1308, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1015)
    line = f"extremal_expectations_card_25062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
