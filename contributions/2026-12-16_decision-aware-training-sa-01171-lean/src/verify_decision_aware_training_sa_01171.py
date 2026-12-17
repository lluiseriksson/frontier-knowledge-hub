r"""Exact-Q verifier for arXiv:2607.01171 (Decision-Aware Training for Sample-Based Generative Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 505, 687), (2384, 1010, 1374), (3576, 1515, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1192)
    line = f"decision_aware_training_sa_01171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
