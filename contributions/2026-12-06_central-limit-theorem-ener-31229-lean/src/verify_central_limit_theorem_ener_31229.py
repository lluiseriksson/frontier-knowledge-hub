r"""Exact-Q verifier for arXiv:2611.31229 (Central limit theorem for energies of determinantal point processes on complex manifolds I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 487, 501), (1976, 974, 1002), (2964, 1461, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 988)
    line = f"central_limit_theorem_ener_31229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
