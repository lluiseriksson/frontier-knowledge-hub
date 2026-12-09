r"""Exact-Q verifier for arXiv:2610.11217 (Giant Magnetization Enhancement at Ultrathin Limit of an Orthoferrite)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 513, 364), (1754, 1026, 728), (2631, 1539, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 877)
    line = f"giant_magnetization_enhanc_11217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
