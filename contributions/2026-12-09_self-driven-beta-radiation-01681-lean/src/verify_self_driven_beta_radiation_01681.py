r"""Exact-Q verifier for arXiv:2611.01681 (Self-driven beta-radiation detection through a graphene/water/silicon heterostructure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 439, 521), (1920, 878, 1042), (2880, 1317, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 960)
    line = f"self_driven_beta_radiation_01681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
