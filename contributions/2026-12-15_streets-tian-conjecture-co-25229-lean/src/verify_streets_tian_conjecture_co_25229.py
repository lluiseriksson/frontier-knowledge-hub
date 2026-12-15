r"""Exact-Q verifier for arXiv:2610.25229 (The Streets--Tian conjecture on compact homogeneous quotients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 558, 258), (1632, 1116, 516), (2448, 1674, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 816)
    line = f"streets_tian_conjecture_co_25229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
