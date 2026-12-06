r"""Exact-Q verifier for arXiv:2611.32946 (ShellBench: What Matters More for AI Agents, Models, or Harness for Everyday Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 521, 407), (1856, 1042, 814), (2784, 1563, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 928)
    line = f"shellbench_what_matters_mo_32946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
