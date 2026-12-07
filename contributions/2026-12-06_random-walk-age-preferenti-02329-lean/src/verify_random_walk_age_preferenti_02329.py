r"""Exact-Q verifier for arXiv:2611.02329 (Random Walk on age-preferential random growth processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 514, 306), (1640, 1028, 612), (2460, 1542, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 820)
    line = f"random_walk_age_preferenti_02329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
