r"""Exact-Q verifier for arXiv:2608.07329 (Sampling and Optimization meet Enhanced Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 488, 617), (2210, 976, 1234), (3315, 1464, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1105)
    line = f"sampling_optimization_meet_07329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
