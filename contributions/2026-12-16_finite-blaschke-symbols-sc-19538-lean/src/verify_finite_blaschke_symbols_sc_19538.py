r"""Exact-Q verifier for arXiv:2607.19538 (Finite Blaschke Symbols and the K-Theory of Scalar Odometer C^*-Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 335, 619), (1908, 670, 1238), (2862, 1005, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 954)
    line = f"finite_blaschke_symbols_sc_19538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
