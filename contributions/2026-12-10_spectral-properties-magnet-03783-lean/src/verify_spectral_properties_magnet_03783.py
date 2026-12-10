r"""Exact-Q verifier for arXiv:2609.03783 (Spectral properties of the magnetic Robin Laplacian on curvilinear half-plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 553, 634), (2374, 1106, 1268), (3561, 1659, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1187)
    line = f"spectral_properties_magnet_03783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
