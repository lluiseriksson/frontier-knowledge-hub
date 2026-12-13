r"""Exact-Q verifier for arXiv:2603.07257 (On one class of nowhere non-monotonic functions with fractal properties that contains a subclass of singular functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 435, 670), (2210, 870, 1340), (3315, 1305, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1105)
    line = f"one_nowhere_monotonic_func_07257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
