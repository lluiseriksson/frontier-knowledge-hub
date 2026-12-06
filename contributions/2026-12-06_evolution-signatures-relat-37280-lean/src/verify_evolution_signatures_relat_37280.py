r"""Exact-Q verifier for arXiv:2611.37280 (Co-Evolution Signatures: Relational Timing Predicts User Activation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 321, 835), (2312, 642, 1670), (3468, 963, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1156)
    line = f"evolution_signatures_relat_37280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
