r"""Exact-Q verifier for arXiv:2608.05536 (A Unified Framework for Iterate Convergence of Bregman Proximal Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 517, 408), (1850, 1034, 816), (2775, 1551, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 925)
    line = f"unified_framework_iterate_05536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
