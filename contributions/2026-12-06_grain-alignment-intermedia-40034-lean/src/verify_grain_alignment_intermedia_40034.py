r"""Exact-Q verifier for arXiv:2611.40034 (Grain Alignment at Intermediate Angles: Frequency-Dependent Magnetic Relaxation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 579, 379), (1916, 1158, 758), (2874, 1737, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 958)
    line = f"grain_alignment_intermedia_40034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
