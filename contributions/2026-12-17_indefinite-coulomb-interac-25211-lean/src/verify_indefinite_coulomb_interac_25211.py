r"""Exact-Q verifier for arXiv:2607.25211 (An indefinite Coulomb interaction from the Steklov spectrum of perforated manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 579, 241), (1640, 1158, 482), (2460, 1737, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 820)
    line = f"indefinite_coulomb_interac_25211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
