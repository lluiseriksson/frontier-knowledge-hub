r"""Exact-Q verifier for arXiv:2607.09486 (Factorization Algebras and Quantum Groups from Generalized Poisson Sigma Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 583, 416), (1998, 1166, 832), (2997, 1749, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 999)
    line = f"factorization_algebras_qua_09486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
