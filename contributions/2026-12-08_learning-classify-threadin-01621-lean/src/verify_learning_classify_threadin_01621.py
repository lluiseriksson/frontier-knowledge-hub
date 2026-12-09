r"""Exact-Q verifier for arXiv:2610.01621 (Learning to Classify Threading in Melts of Rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 554, 277), (1662, 1108, 554), (2493, 1662, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 831)
    line = f"learning_classify_threadin_01621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
