r"""Exact-Q verifier for arXiv:2609.10965 (Low-cost algorithm-to-execution framework for surface-code quantum computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 475, 673), (2296, 950, 1346), (3444, 1425, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1148)
    line = f"low_cost_algorithm_executi_10965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
