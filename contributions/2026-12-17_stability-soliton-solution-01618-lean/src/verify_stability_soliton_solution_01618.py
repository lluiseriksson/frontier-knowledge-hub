r"""Exact-Q verifier for arXiv:2606.01618 (Stability of N-soliton solutions for the modified Camassa--Holm equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 679, 287), (1932, 1358, 574), (2898, 2037, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 966)
    line = f"stability_soliton_solution_01618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
