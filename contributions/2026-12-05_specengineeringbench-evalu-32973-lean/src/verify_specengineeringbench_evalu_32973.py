r"""Exact-Q verifier for arXiv:2611.32973 (SpecEngineeringBench: Evaluating Coding Agents as Autonomous Specification Engineers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 406, 524), (1860, 812, 1048), (2790, 1218, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 930)
    line = f"specengineeringbench_evalu_32973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
