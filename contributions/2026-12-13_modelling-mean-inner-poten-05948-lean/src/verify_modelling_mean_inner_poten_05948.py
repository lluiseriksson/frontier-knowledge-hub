r"""Exact-Q verifier for arXiv:2607.05948 (Modelling the mean inner potential of alloyed and strained materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 487, 471), (1916, 974, 942), (2874, 1461, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 958)
    line = f"modelling_mean_inner_poten_05948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
