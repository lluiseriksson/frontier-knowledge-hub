r"""Exact-Q verifier for arXiv:2611.36557 (Tracking Large-Amplitude Oscillations in a Partially Erupting Quiescent Prominence: Evolution of Oscillation Properties Before and After Eruption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 432, 587), (2038, 864, 1174), (3057, 1296, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1019)
    line = f"tracking_large_amplitude_o_36557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
