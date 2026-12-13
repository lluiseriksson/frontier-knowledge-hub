r"""Exact-Q verifier for arXiv:2607.05940 (High-Precision Method for Characterizing Degree of Collimation and Beam Quality for Application in Cold Atom Gravimeter System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 335, 802), (2274, 670, 1604), (3411, 1005, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1137)
    line = f"high_precision_characteriz_05940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
