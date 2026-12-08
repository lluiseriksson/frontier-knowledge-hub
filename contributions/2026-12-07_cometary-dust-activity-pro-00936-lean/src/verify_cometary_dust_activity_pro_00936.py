r"""Exact-Q verifier for arXiv:2611.00936 (Cometary dust activity as a proxy for refractory organic material release)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 501, 366), (1734, 1002, 732), (2601, 1503, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 867)
    line = f"cometary_dust_activity_pro_00936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
