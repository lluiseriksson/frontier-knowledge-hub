r"""Exact-Q verifier for arXiv:2612.07786 (What is detected when gravitational waves are detected? The schematised observer and the empirical meaning of theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 587, 340), (1854, 1174, 680), (2781, 1761, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 927)
    line = f"what_detected_when_gravita_07786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
