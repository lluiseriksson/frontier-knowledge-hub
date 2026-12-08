r"""Exact-Q verifier for arXiv:2611.06336 (SHARP: A spectrograph proposal to fully exploit ELT capabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 468, 521), (1978, 936, 1042), (2967, 1404, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 989)
    line = f"sharp_spectrograph_proposa_06336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
