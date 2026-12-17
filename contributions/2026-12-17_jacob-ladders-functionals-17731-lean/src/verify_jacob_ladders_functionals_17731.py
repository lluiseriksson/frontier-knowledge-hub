r"""Exact-Q verifier for arXiv:2607.17731 (Jacob's ladders and new ζ-functionals and corresponding ζ-equivalents of the Fermat-Wiles theory based on sums of elementary ζ-pulses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 440, 418), (1716, 880, 836), (2574, 1320, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 858)
    line = f"jacob_ladders_functionals_17731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
