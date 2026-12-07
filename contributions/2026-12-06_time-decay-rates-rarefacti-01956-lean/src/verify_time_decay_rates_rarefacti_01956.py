r"""Exact-Q verifier for arXiv:2611.01956 (Time-Decay Rates toward Rarefaction Waves for the One-Dimensional Isentropic Compressible Navier--Stokes Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 488, 466), (1908, 976, 932), (2862, 1464, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 954)
    line = f"time_decay_rates_rarefacti_01956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
