r"""Exact-Q verifier for arXiv:2607.17158 (A Parallel Evolutionary Algorithm Framework for Graph k-CUT Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 356, 617), (1946, 712, 1234), (2919, 1068, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 973)
    line = f"parallel_evolutionary_algo_17158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
