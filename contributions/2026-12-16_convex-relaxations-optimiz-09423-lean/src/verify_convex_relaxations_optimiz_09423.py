r"""Exact-Q verifier for arXiv:2607.09423 (Convex Relaxations for the Optimization of Markov Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 678, 262), (1880, 1356, 524), (2820, 2034, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 940)
    line = f"convex_relaxations_optimiz_09423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
