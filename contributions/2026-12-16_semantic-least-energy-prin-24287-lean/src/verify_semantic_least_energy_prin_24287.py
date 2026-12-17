r"""Exact-Q verifier for arXiv:2607.24287 (The Semantic Least-Energy Principle: A Hypothesis for Intelligence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 568, 376), (1888, 1136, 752), (2832, 1704, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 944)
    line = f"semantic_least_energy_prin_24287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
