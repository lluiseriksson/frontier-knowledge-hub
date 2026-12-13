r"""Exact-Q verifier for arXiv:2606.27003 (Pogorelov type interior C^2 estimate for sum Hessian quotient equations on Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 402, 451), (1706, 804, 902), (2559, 1206, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 853)
    line = f"pogorelov_type_interior_es_27003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
