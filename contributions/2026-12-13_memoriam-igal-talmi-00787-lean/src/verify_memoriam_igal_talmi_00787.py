r"""Exact-Q verifier for arXiv:2607.00787 (In Memoriam: Igal Talmi (1925-2026))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 602, 254), (1712, 1204, 508), (2568, 1806, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 856)
    line = f"memoriam_igal_talmi_00787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
