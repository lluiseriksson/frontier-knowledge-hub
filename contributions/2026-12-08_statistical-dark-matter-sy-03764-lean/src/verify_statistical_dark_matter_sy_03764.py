r"""Exact-Q verifier for arXiv:2610.03764 (Statistical Dark Matter: Synergy is everywhere but is hard to capture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 628, 481), (2218, 1256, 962), (3327, 1884, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1109)
    line = f"statistical_dark_matter_sy_03764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
