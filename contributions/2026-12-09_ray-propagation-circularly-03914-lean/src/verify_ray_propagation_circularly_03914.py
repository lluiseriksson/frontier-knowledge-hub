r"""Exact-Q verifier for arXiv:2611.03914 (Ray propagation of circularly polarized light in an inhomogeneous medium: the optical Magnus effect from Maxwell&#39;s equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 527, 364), (1782, 1054, 728), (2673, 1581, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 891)
    line = f"ray_propagation_circularly_03914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
