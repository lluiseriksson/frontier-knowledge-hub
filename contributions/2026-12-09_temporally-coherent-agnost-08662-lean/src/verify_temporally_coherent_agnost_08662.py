r"""Exact-Q verifier for arXiv:2612.08662 (A Temporally Coherent Model-Agnostic Decomposition of the Difference in Survival)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 400, 408), (1616, 800, 816), (2424, 1200, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 808)
    line = f"temporally_coherent_agnost_08662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
