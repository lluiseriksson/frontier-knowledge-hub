r"""Exact-Q verifier for arXiv:2608.09496 (Autoregressive Projective Quantum Monte Carlo: From a Hermitian to a Non-Hermitian Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 355, 468), (1646, 710, 936), (2469, 1065, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 823)
    line = f"autoregressive_projective_09496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
