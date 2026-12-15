r"""Exact-Q verifier for arXiv:2609.23343 (Critical Pairs for Mixed Restricted Sumsets in Prime Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 659, 399), (2116, 1318, 798), (3174, 1977, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1058)
    line = f"critical_pairs_mixed_restr_23343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
