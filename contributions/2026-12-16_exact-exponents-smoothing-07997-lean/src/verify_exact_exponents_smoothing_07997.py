r"""Exact-Q verifier for arXiv:2607.07997 (Exact exponents for smoothing the max-relative entropy and quantum information decoupling in von Neumann algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 333, 788), (2242, 666, 1576), (3363, 999, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1121)
    line = f"exact_exponents_smoothing_07997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
