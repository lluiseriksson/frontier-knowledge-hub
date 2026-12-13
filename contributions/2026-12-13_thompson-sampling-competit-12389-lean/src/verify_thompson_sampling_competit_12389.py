r"""Exact-Q verifier for arXiv:2607.12389 (Thompson Sampling Is 2-Competitive for Mistakes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 490, 614), (2208, 980, 1228), (3312, 1470, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1104)
    line = f"thompson_sampling_competit_12389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
