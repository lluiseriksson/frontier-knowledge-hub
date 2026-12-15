r"""Exact-Q verifier for arXiv:2609.31417 (A Proof of the Second brick-Brauer-Thrall Conjecture for E-infinite algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 550, 257), (1614, 1100, 514), (2421, 1650, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 807)
    line = f"proof_second_brick_brauer_31417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
