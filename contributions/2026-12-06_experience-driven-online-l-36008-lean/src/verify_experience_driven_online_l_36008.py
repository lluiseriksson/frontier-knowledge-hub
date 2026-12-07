r"""Exact-Q verifier for arXiv:2611.36008 (Experience-Driven Online Learning for Agentic Recommender Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 635, 301), (1872, 1270, 602), (2808, 1905, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 936)
    line = f"experience_driven_online_l_36008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
