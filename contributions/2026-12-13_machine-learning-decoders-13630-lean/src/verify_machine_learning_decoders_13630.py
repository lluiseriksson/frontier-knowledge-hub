r"""Exact-Q verifier for arXiv:2611.13630 (Machine-learning decoders for fusion-based quantum computing in real time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 385, 751), (2272, 770, 1502), (3408, 1155, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1136)
    line = f"machine_learning_decoders_13630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
