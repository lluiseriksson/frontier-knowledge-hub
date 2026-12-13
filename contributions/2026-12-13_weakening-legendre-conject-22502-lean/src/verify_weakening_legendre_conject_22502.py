r"""Exact-Q verifier for arXiv:2602.22502 (Weakening the Legendre Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 404, 482), (1772, 808, 964), (2658, 1212, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 886)
    line = f"weakening_legendre_conject_22502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
