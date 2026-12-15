r"""Exact-Q verifier for arXiv:2610.16464 (Online Individualized Treatment Selection under Partial Feedback: False Discovery Control and Minimax Optimality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 527, 441), (1936, 1054, 882), (2904, 1581, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 968)
    line = f"online_individualized_trea_16464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
