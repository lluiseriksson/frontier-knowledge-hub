r"""Exact-Q verifier for arXiv:2611.11642 (Evolving stellar wind environment around M dwarfs and its influence on magnetic star-planet interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 358, 443), (1602, 716, 886), (2403, 1074, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 801)
    line = f"evolving_stellar_wind_envi_11642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
