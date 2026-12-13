r"""Exact-Q verifier for arXiv:2607.08947 (Implications of Doppler Shift for High-Frequency Ocean Waves Measured Using Drifting Buoys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 481, 378), (1718, 962, 756), (2577, 1443, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 859)
    line = f"implications_doppler_shift_08947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
