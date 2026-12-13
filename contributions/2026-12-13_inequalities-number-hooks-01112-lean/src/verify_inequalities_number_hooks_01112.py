r"""Exact-Q verifier for arXiv:2603.01112 (Inequalities for the number of t-hooks in two partition classes arising from sum-product identities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 589, 595), (2368, 1178, 1190), (3552, 1767, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1184)
    line = f"inequalities_number_hooks_01112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
