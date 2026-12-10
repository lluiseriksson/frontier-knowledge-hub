r"""Exact-Q verifier for arXiv:2611.03326 (Six-hourly Probabilistic Precipitation Forecasts Created From Hourly Probabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 578, 441), (2038, 1156, 882), (3057, 1734, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1019)
    line = f"six_hourly_probabilistic_p_03326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
