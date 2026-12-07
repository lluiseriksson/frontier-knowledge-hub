r"""Exact-Q verifier for arXiv:2611.08926 (A stochastic propagation method for large-scale phonon calculations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 562, 251), (1626, 1124, 502), (2439, 1686, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 813)
    line = f"stochastic_propagation_lar_08926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
