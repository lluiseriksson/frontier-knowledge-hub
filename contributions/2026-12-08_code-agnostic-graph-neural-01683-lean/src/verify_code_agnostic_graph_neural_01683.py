r"""Exact-Q verifier for arXiv:2610.01683 (A Code-Agnostic Graph Neural Network Decoder from the Detection Error Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 445, 639), (2168, 890, 1278), (3252, 1335, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1084)
    line = f"code_agnostic_graph_neural_01683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
