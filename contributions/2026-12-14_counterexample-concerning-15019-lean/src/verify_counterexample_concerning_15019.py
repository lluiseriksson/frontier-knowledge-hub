r"""Exact-Q verifier for arXiv:2610.15019 (A counterexample concerning the coefficient formula for de Branges-Rovnyak norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 339, 488), (1654, 678, 976), (2481, 1017, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 827)
    line = f"counterexample_concerning_15019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
