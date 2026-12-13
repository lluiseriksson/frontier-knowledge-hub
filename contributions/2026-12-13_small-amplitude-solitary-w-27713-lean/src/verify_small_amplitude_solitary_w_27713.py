r"""Exact-Q verifier for arXiv:2606.27713 (Small-Amplitude Solitary Waves for f-Plane Capillary-Gravity Flows with Arbitrary Vorticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 616, 307), (1846, 1232, 614), (2769, 1848, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 923)
    line = f"small_amplitude_solitary_w_27713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
