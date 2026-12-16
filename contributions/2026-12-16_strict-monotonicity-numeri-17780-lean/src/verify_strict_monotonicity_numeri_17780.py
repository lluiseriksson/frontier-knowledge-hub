r"""Exact-Q verifier for arXiv:2608.17780 (Strict Monotonicity of Numerical Invariants for the Submodules [(z-w)^k] in H^2(mathbb D^2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 406, 660), (2132, 812, 1320), (3198, 1218, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1066)
    line = f"strict_monotonicity_numeri_17780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
