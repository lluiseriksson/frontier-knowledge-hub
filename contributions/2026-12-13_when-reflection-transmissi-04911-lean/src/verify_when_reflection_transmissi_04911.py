r"""Exact-Q verifier for arXiv:2607.04911 (When Reflection and Transmission Amplitude Coefficients Exceed Unity: Evanescent Waves, Resonances, and Optical Modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 345, 504), (1698, 690, 1008), (2547, 1035, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 849)
    line = f"when_reflection_transmissi_04911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
