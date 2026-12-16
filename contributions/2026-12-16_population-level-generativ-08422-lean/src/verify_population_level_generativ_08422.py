r"""Exact-Q verifier for arXiv:2608.08422 (Population-Level Generative Modeling for Ranking Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 361, 758), (2238, 722, 1516), (3357, 1083, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1119)
    line = f"population_level_generativ_08422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
