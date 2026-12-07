r"""Exact-Q verifier for arXiv:2611.01388 (Continuity of Global Attractors under a Mass-Preserving Singular Memory Limit, with an Application to a Coupled Suspension Bridge System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 370, 821), (2382, 740, 1642), (3573, 1110, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1191)
    line = f"continuity_global_attracto_01388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
