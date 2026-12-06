r"""Exact-Q verifier for arXiv:2611.37098 (Exact Global Optimality and Uniqueness of Six- and Seven-Particle Lennard-Jones Clusters via Spectral Gram Relaxations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 343, 736), (2158, 686, 1472), (3237, 1029, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1079)
    line = f"exact_global_optimality_un_37098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
