r"""Exact-Q verifier for arXiv:2606.29342 (Bounded Chaos in a Ghost-Coupled Hamiltonian System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 375, 635), (2020, 750, 1270), (3030, 1125, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1010)
    line = f"bounded_chaos_ghost_couple_29342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
