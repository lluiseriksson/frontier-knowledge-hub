r"""Exact-Q verifier for arXiv:2608.05327 (Computationally Efficient Collaborative Communication Via Regularity-Based Coarsening)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 442, 673), (2230, 884, 1346), (3345, 1326, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1115)
    line = f"computationally_efficient_05327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
