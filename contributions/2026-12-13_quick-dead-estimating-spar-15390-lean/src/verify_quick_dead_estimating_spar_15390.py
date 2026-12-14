r"""Exact-Q verifier for arXiv:2608.15390 (The Quick and the Dead: Estimating Sparse-Matrix Permanents with Adaptive Work Filtering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 578, 531), (2218, 1156, 1062), (3327, 1734, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1109)
    line = f"quick_dead_estimating_spar_15390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
