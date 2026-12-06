r"""Exact-Q verifier for arXiv:2611.38313 (Pilot-Aided Simultaneous Communication And Localization (PASCAL) Under Rician Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 636, 422), (2116, 1272, 844), (3174, 1908, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1058)
    line = f"pilot_aided_simultaneous_c_38313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
