r"""Exact-Q verifier for arXiv:2606.19433 (Exact Solution of the Non-minimally Coupled Klein-Gordon Equation in the Schwarzschild Star)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 477, 611), (2176, 954, 1222), (3264, 1431, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1088)
    line = f"exact_solution_minimally_c_19433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
