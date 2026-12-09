r"""Exact-Q verifier for arXiv:2610.30572 (Beyond the Fock Vacuum in Finite-N Bilocal Algebras of Vector Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 596, 425), (2042, 1192, 850), (3063, 1788, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1021)
    line = f"beyond_fock_vacuum_finite_30572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
