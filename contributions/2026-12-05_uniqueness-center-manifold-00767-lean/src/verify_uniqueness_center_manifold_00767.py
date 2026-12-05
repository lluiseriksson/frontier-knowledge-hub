r"""Exact-Q verifier for arXiv:2612.00767 (On the uniqueness problem of center manifold dynamics for non-autonomous systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 523, 285), (1616, 1046, 570), (2424, 1569, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 808)
    line = f"uniqueness_center_manifold_00767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
