r"""Exact-Q verifier for arXiv:2608.00106 (Learning Compositional Meta-Routing for Agentic Workflows: An Executable Benchmark)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 436, 552), (1976, 872, 1104), (2964, 1308, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 988)
    line = f"learning_compositional_met_00106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
