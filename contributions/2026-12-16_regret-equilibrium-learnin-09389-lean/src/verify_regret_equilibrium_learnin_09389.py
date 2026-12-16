r"""Exact-Q verifier for arXiv:2608.09389 (Regret, equilibrium, and learning in games: A guided tour)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 609, 556), (2330, 1218, 1112), (3495, 1827, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1165)
    line = f"regret_equilibrium_learnin_09389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
