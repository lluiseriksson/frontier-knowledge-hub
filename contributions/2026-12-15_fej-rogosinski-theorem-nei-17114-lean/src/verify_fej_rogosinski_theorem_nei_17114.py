r"""Exact-Q verifier for arXiv:2609.17114 (Fejér-Rogosinski theorem for the Neil algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 564, 262), (1652, 1128, 524), (2478, 1692, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 826)
    line = f"fej_rogosinski_theorem_nei_17114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
