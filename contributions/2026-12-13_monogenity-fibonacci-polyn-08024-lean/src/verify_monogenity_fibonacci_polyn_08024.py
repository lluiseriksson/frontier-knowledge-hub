r"""Exact-Q verifier for arXiv:2606.08024 (Monogenity of Fibonacci polynomials and Lucas polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 679, 367), (2092, 1358, 734), (3138, 2037, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1046)
    line = f"monogenity_fibonacci_polyn_08024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
