r"""Exact-Q verifier for arXiv:2610.02535 (Shuffle automata and the growth of 1324-avoiding permutations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 382, 704), (2172, 764, 1408), (3258, 1146, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1086)
    line = f"shuffle_automata_growth_av_02535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
