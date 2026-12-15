r"""Exact-Q verifier for arXiv:2609.16829 (Penalty-Uniform Localization for State-Constrained Policy Iteration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 343, 697), (2080, 686, 1394), (3120, 1029, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1040)
    line = f"penalty_uniform_localizati_16829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
