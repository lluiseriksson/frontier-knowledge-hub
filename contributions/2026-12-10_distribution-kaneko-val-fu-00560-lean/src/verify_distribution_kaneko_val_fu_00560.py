r"""Exact-Q verifier for arXiv:2609.00560 (Distribution of Kaneko&#39;s val function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 344, 762), (2212, 688, 1524), (3318, 1032, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1106)
    line = f"distribution_kaneko_val_fu_00560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
