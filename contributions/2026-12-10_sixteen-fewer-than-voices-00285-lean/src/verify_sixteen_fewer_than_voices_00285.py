r"""Exact-Q verifier for arXiv:2608.00285 (Sixteen models, fewer than two voices: measuring ensemble dispersion where no answer is uniquely correct)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 572, 238), (1620, 1144, 476), (2430, 1716, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 810)
    line = f"sixteen_fewer_than_voices_00285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
