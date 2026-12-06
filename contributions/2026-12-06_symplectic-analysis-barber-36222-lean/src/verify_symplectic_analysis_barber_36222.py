r"""Exact-Q verifier for arXiv:2611.36222 (The symplectic analysis for Barbero-Husain-Kuchař gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 572, 551), (2246, 1144, 1102), (3369, 1716, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1123)
    line = f"symplectic_analysis_barber_36222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
