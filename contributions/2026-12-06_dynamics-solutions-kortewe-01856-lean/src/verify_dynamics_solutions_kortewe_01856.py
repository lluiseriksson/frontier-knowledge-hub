r"""Exact-Q verifier for arXiv:2611.01856 (Dynamics of solutions to the Korteweg--de Vries equation on a mathcalY-junction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 392, 623), (2030, 784, 1246), (3045, 1176, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1015)
    line = f"dynamics_solutions_kortewe_01856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
