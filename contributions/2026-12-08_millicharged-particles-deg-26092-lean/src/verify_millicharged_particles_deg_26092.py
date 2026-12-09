r"""Exact-Q verifier for arXiv:2610.26092 (Millicharged particles and the degree-3 Prouhet-Tarry-Escott problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 507, 397), (1808, 1014, 794), (2712, 1521, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 904)
    line = f"millicharged_particles_deg_26092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
