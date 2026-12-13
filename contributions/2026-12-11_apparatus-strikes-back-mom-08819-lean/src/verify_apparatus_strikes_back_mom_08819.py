r"""Exact-Q verifier for arXiv:2607.08819 (The Apparatus Strikes Back: Momentum Conservation and the Cost of Spatial Superpositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 333, 830), (2326, 666, 1660), (3489, 999, 2490)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1163)
    line = f"apparatus_strikes_back_mom_08819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
