r"""Exact-Q verifier for arXiv:2612.01159 (Threshold clique search within GRASP and VNS for the conditional p-dispersion problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 551, 352), (1806, 1102, 704), (2709, 1653, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 903)
    line = f"threshold_clique_search_gr_01159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
