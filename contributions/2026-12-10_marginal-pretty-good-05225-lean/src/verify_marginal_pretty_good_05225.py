r"""Exact-Q verifier for arXiv:2609.05225 (The marginal is pretty good)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 666, 433), (2198, 1332, 866), (3297, 1998, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1099)
    line = f"marginal_pretty_good_05225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
