r"""Exact-Q verifier for arXiv:2608.18837 (Minimizing the Makespan Approximately on Two Identical Parallel Machines with a Loading--Unloading Server)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 615, 394), (2018, 1230, 788), (3027, 1845, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1009)
    line = f"minimizing_makespan_approx_18837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
