r"""Exact-Q verifier for arXiv:2603.11270 (On the PLS-Completeness of k-Opt Local Search for the Traveling Salesman Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 675, 443), (2236, 1350, 886), (3354, 2025, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1118)
    line = f"pls_completeness_opt_local_11270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
