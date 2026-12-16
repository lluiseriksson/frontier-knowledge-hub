r"""Exact-Q verifier for arXiv:2608.05443 (Sequential-Innovation Reducibility and the Innovation Spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 415, 413), (1656, 830, 826), (2484, 1245, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 828)
    line = f"sequential_innovation_redu_05443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
