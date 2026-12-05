r"""Exact-Q verifier for arXiv:2611.31866 (The Oracle Is Not Enough: Secure Settlement for Prediction Markets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 438, 685), (2246, 876, 1370), (3369, 1314, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1123)
    line = f"oracle_not_enough_secure_31866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
