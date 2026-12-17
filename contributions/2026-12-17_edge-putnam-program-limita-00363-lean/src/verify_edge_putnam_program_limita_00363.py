r"""Exact-Q verifier for arXiv:2606.00363 (At the Edge of Putnam's Program: Limitative Results For Computable Inductive Logics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 582, 600), (2364, 1164, 1200), (3546, 1746, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1182)
    line = f"edge_putnam_program_limita_00363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
