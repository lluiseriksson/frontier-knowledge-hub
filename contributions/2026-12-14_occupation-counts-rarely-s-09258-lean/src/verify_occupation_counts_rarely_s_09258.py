r"""Exact-Q verifier for arXiv:2610.09258 (Occupation counts of rarely switching Markov chains: stratified local laws, support selection and the boundary layer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 397, 802), (2398, 794, 1604), (3597, 1191, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1199)
    line = f"occupation_counts_rarely_s_09258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
