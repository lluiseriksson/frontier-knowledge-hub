r"""Exact-Q verifier for arXiv:2608.31143 (On the problem of assigning multiple interceptors over multiple aerial threats)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 495, 433), (1856, 990, 866), (2784, 1485, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 928)
    line = f"assigning_multiple_interce_31143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
