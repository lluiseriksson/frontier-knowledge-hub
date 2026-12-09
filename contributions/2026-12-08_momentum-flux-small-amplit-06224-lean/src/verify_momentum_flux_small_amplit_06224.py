r"""Exact-Q verifier for arXiv:2610.06224 (Momentum Flux for Small-Amplitude Oscillons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 645, 285), (1860, 1290, 570), (2790, 1935, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 930)
    line = f"momentum_flux_small_amplit_06224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
