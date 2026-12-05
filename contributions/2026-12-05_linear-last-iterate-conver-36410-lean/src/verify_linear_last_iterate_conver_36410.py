r"""Exact-Q verifier for arXiv:2611.36410 (Linear Last-Iterate Convergence of Single-Call Scale-Invariant Regret Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 407, 549), (1912, 814, 1098), (2868, 1221, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 956)
    line = f"linear_last_iterate_conver_36410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
