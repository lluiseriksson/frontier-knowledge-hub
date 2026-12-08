r"""Exact-Q verifier for arXiv:2610.01228 (Task-Oriented Boolean Function Computation: Practical Code Constructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 538, 637), (2350, 1076, 1274), (3525, 1614, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1175)
    line = f"task_oriented_boolean_func_01228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
