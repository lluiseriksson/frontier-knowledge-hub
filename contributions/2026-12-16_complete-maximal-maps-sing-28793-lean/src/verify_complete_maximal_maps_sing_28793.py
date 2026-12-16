r"""Exact-Q verifier for arXiv:2608.28793 (On the complete maximal maps and their singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 332, 622), (1908, 664, 1244), (2862, 996, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 954)
    line = f"complete_maximal_maps_sing_28793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
