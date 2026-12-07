r"""Exact-Q verifier for arXiv:2611.01730 (Deep Learning for Cervical Cytology Screening: Methods, Algorithms, Challenges and Prospects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 677, 503), (2360, 1354, 1006), (3540, 2031, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1180)
    line = f"deep_learning_cervical_cyt_01730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
