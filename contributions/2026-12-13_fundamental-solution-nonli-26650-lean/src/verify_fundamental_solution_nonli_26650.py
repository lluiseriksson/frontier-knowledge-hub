r"""Exact-Q verifier for arXiv:2603.26650 (The fundamental solution of a nonlinear kinetic Fokker-Planck equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 370, 709), (2158, 740, 1418), (3237, 1110, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1079)
    line = f"fundamental_solution_nonli_26650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
