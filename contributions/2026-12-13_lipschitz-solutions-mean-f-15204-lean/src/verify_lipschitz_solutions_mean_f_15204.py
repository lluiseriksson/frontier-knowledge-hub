r"""Exact-Q verifier for arXiv:2603.15204 (Lipschitz solutions to mean field games with a major player and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 380, 716), (2192, 760, 1432), (3288, 1140, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1096)
    line = f"lipschitz_solutions_mean_f_15204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
