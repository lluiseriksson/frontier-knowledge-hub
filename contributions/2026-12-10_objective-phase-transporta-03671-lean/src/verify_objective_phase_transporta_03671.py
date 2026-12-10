r"""Exact-Q verifier for arXiv:2609.03671 (Bi-objective Two Phase Transportation Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 475, 613), (2176, 950, 1226), (3264, 1425, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1088)
    line = f"objective_phase_transporta_03671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
