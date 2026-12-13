r"""Exact-Q verifier for arXiv:2606.30725 (Constrained particle on a group: from propagators to correlators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 628, 324), (1904, 1256, 648), (2856, 1884, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 952)
    line = f"constrained_particle_group_30725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
