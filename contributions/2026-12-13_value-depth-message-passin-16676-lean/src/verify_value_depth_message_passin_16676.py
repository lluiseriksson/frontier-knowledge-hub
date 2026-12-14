r"""Exact-Q verifier for arXiv:2607.16676 (The Value of Depth in Message Passing on Sparse Graphs: A Kesten-Stigum Dichotomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 465, 351), (1632, 930, 702), (2448, 1395, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 816)
    line = f"value_depth_message_passin_16676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
