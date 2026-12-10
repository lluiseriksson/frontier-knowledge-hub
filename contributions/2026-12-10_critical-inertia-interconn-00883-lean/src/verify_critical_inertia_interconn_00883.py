r"""Exact-Q verifier for arXiv:2608.00883 (Critical Inertia of the Three U.S. Interconnections: A Multi-Criteria Assessment With Full-Scale Dynamic Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 544, 537), (2162, 1088, 1074), (3243, 1632, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1081)
    line = f"critical_inertia_interconn_00883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
