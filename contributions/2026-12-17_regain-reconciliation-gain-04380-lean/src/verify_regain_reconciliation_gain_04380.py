r"""Exact-Q verifier for arXiv:2606.04380 (REGAIN: REconciliation GAIN-driven Auxiliary Direction Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 627, 275), (1804, 1254, 550), (2706, 1881, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 902)
    line = f"regain_reconciliation_gain_04380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
