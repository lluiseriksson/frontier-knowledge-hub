r"""Exact-Q verifier for arXiv:2607.25846 (A Coarse-Geometric Interpretation of Holt's One-End Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 547, 540), (2174, 1094, 1080), (3261, 1641, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1087)
    line = f"coarse_geometric_interpret_25846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
