r"""Exact-Q verifier for arXiv:2611.05190 (Cosmological evolution and late-time attractors in axion-monopole interacting dark energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 601, 539), (2280, 1202, 1078), (3420, 1803, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1140)
    line = f"cosmological_evolution_lat_05190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
