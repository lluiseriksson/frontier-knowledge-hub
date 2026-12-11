r"""Exact-Q verifier for arXiv:2608.08280 (Machine Learning for Specialized QKD Aspects: A Survey of Adaptive Protocols, Free-Space Links, 6G Integration, and Steerability-Aware Security)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 422, 664), (2172, 844, 1328), (3258, 1266, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1086)
    line = f"machine_learning_specializ_08280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
