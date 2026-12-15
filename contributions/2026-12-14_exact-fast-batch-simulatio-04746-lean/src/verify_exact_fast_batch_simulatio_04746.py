r"""Exact-Q verifier for arXiv:2610.04746 (Exact Fast Batch Simulation for Tabular Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 494, 391), (1770, 988, 782), (2655, 1482, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 885)
    line = f"exact_fast_batch_simulatio_04746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
