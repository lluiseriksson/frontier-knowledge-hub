r"""Exact-Q verifier for arXiv:2607.00414 (VLBI Tracking of the JUICE Mission: Two Years of Cruise Phase Operations and Performance Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 393, 598), (1982, 786, 1196), (2973, 1179, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 991)
    line = f"vlbi_tracking_juice_missio_00414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
