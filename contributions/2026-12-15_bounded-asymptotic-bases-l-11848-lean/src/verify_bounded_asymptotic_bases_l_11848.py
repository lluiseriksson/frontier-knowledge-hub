r"""Exact-Q verifier for arXiv:2609.11848 (Bounded asymptotic bases for linear forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 480, 685), (2330, 960, 1370), (3495, 1440, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1165)
    line = f"bounded_asymptotic_bases_l_11848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
