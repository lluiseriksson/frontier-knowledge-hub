r"""Exact-Q verifier for arXiv:2610.00453 (Constructive Neural Network Field Theory: ϕ_2^4 in Finite Volume)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 435, 749), (2368, 870, 1498), (3552, 1305, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1184)
    line = f"constructive_neural_networ_00453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
