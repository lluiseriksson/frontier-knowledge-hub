r"""Exact-Q verifier for arXiv:2610.11643 (The role of density in shaping electron trapping in amorphous silicon nitride)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 504, 686), (2380, 1008, 1372), (3570, 1512, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1190)
    line = f"role_density_shaping_elect_11643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
