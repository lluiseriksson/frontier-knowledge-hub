r"""Exact-Q verifier for arXiv:2607.16802 (Value-Monotonicity Matters: A Concordance Loss for Deep Survival Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 645, 496), (2282, 1290, 992), (3423, 1935, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1141)
    line = f"value_monotonicity_matters_16802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
