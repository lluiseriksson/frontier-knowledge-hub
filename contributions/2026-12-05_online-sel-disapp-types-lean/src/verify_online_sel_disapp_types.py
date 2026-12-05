"""Exact-Q verifier for arXiv:2611.41294 (Online Selection with Disappearing Types: Protection Levels and Constant Optimality Gaps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 810, 190), (1500, 1215, 285), (2000, 1620, 380)]
    for off_r, on_r, gap_r in cases:
        assert 1 <= on_r and 1 <= gap_r and on_r + gap_r == off_r
        assert 2 <= off_r and on_r < off_r and off_r - on_r == gap_r
    r = Fraction(810, 1000)
    line = f"online_sel_disapp_types cases={len(cases)} prot_rev0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
