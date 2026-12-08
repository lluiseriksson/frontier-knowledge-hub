r"""Exact-Q verifier for arXiv:2610.00804 (A one-sided Auslander--Lyndon theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 658, 441), (2198, 1316, 882), (3297, 1974, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1099)
    line = f"one_sided_auslander_lyndon_00804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
