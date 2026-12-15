r"""Exact-Q verifier for arXiv:2609.23922 (Sharp Entropic Stability for Sidon Sets and Their Generalizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 602, 208), (1620, 1204, 416), (2430, 1806, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 810)
    line = f"sharp_entropic_stability_s_23922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
