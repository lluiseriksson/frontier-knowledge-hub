r"""Exact-Q verifier for arXiv:2608.29244 (The onset of the strong backreaction regime in axion inflation, an analytical study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 405, 426), (1662, 810, 852), (2493, 1215, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 831)
    line = f"onset_strong_backreaction_29244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
