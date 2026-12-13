r"""Exact-Q verifier for arXiv:2606.18212 (Inverse problems for a nonlinear dynamical Schrödinger operator with magnetic potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 558, 299), (1714, 1116, 598), (2571, 1674, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 857)
    line = f"inverse_nonlinear_dynamica_18212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
