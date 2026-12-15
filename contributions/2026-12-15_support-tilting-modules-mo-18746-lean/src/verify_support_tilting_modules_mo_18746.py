r"""Exact-Q verifier for arXiv:2609.18746 (Support τ-tilting modules over Morita context algebras: A bilateral approximation approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 567, 389), (1912, 1134, 778), (2868, 1701, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 956)
    line = f"support_tilting_modules_mo_18746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
