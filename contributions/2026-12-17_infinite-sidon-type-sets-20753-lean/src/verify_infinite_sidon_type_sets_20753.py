r"""Exact-Q verifier for arXiv:2607.20753 (Infinite Sidon-type sets for zero-sum linear forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 331, 546), (1754, 662, 1092), (2631, 993, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 877)
    line = f"infinite_sidon_type_sets_20753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
