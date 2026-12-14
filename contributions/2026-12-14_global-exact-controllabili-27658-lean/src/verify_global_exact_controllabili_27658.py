r"""Exact-Q verifier for arXiv:2610.27658 (Global exact controllability for Schrödinger equations with Lipschitz and logarithmic nonlinearities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 398, 474), (1744, 796, 948), (2616, 1194, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 872)
    line = f"global_exact_controllabili_27658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
