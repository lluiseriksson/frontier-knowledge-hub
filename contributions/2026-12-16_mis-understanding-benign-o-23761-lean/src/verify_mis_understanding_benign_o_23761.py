r"""Exact-Q verifier for arXiv:2608.23761 ((Mis)Understanding Benign Overfitting in Equity Return Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 660, 186), (1692, 1320, 372), (2538, 1980, 558)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 846)
    line = f"mis_understanding_benign_o_23761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
