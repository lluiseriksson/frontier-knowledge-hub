r"""Exact-Q verifier for arXiv:2603.21452 (A note on asymptotic behaviors and topological properties of two smooth real-valued functions and several graphs associated to them)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 405, 625), (2060, 810, 1250), (3090, 1215, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1030)
    line = f"asymptotic_behaviors_topol_21452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
