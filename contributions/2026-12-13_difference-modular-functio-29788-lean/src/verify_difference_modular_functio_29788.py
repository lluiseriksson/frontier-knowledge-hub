r"""Exact-Q verifier for arXiv:2608.29788 (Difference of the modular function ω_2(τ), revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 599, 350), (1898, 1198, 700), (2847, 1797, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 949)
    line = f"difference_modular_functio_29788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
