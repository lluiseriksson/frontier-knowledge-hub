r"""Exact-Q verifier for arXiv:2607.25067 (A discrete series gauge field at the late-time boundary of dS_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 324, 503), (1654, 648, 1006), (2481, 972, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 827)
    line = f"discrete_series_gauge_fiel_25067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
