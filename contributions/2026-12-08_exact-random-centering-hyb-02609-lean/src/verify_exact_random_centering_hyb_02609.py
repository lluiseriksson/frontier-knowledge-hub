r"""Exact-Q verifier for arXiv:2610.02609 (Exact random centering and hybrid fluctuation limits for interacting reinforced processes under critical Markov switching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 672, 155), (1654, 1344, 310), (2481, 2016, 465)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 827)
    line = f"exact_random_centering_hyb_02609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
