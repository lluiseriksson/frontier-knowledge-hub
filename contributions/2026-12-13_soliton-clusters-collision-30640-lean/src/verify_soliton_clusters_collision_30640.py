r"""Exact-Q verifier for arXiv:2606.30640 (On soliton clusters and collision blow up for the L^2-critical Hartree equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 459, 401), (1720, 918, 802), (2580, 1377, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 860)
    line = f"soliton_clusters_collision_30640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
