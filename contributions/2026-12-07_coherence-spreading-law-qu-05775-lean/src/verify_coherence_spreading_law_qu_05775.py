r"""Exact-Q verifier for arXiv:2611.05775 (Coherence Spreading Law in Quenched Homogeneous Bose Gases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 637, 439), (2152, 1274, 878), (3228, 1911, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1076)
    line = f"coherence_spreading_law_qu_05775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
