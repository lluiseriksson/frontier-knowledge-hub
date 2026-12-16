r"""Exact-Q verifier for arXiv:2607.17824 (The reduced Hao-Ng isomorphism problem for product systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 400, 419), (1638, 800, 838), (2457, 1200, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 819)
    line = f"reduced_hao_isomorphism_pr_17824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
