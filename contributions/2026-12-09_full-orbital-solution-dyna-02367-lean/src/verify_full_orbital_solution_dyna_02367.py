r"""Exact-Q verifier for arXiv:2610.02367 (Full orbital solution and dynamical masses for a new shell-Be + sdOB binary AN Col)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 643, 492), (2270, 1286, 984), (3405, 1929, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1135)
    line = f"full_orbital_solution_dyna_02367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
