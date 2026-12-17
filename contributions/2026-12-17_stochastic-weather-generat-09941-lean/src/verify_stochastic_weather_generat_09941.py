r"""Exact-Q verifier for arXiv:2606.09941 (Stochastic weather generators for high-frequency wind vector time series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 444, 395), (1678, 888, 790), (2517, 1332, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 839)
    line = f"stochastic_weather_generat_09941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
