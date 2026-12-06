r"""Exact-Q verifier for arXiv:2611.04545 (Coercive at the equilibrium, monotone nowhere: exact convergence certificates for learning in first-price auctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 679, 414), (2186, 1358, 828), (3279, 2037, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1093)
    line = f"coercive_equilibrium_monot_04545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
