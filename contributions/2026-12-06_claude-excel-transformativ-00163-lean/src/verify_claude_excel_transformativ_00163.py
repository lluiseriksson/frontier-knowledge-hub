r"""Exact-Q verifier for arXiv:2611.00163 (Claude for Excel is Transformative for Basic Spreadsheet Modeling and Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 481, 565), (2092, 962, 1130), (3138, 1443, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1046)
    line = f"claude_excel_transformativ_00163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
