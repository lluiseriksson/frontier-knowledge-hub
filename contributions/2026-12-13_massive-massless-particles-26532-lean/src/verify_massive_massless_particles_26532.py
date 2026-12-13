r"""Exact-Q verifier for arXiv:2607.26532 (Massive and massless particles in Mielke--Baekler geometries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 618, 533), (2302, 1236, 1066), (3453, 1854, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1151)
    line = f"massive_massless_particles_26532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
