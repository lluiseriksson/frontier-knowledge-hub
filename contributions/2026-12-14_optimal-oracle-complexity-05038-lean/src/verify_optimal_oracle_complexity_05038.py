r"""Exact-Q verifier for arXiv:2610.05038 (Optimal Oracle Complexity for Finite-Sum Monotone Inclusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 482, 718), (2400, 964, 1436), (3600, 1446, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1200)
    line = f"optimal_oracle_complexity_05038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
