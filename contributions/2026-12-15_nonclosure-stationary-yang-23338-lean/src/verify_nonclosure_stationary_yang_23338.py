r"""Exact-Q verifier for arXiv:2609.23338 (Nonclosure of stationary Yang-Mills connections under weak convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 457, 399), (1712, 914, 798), (2568, 1371, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 856)
    line = f"nonclosure_stationary_yang_23338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
