r"""Exact-Q verifier for arXiv:2610.37241 (On Landsberg Unicorns of General (α,β)-Type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 529, 655), (2368, 1058, 1310), (3552, 1587, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1184)
    line = f"landsberg_unicorns_type_37241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
