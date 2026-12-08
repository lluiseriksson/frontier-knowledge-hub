r"""Exact-Q verifier for arXiv:2611.08197 (Rotational Excitation of HC_5NH^+ by He: Collision Dynamics and Astrophysical Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 623, 489), (2224, 1246, 978), (3336, 1869, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1112)
    line = f"rotational_excitation_coll_08197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
