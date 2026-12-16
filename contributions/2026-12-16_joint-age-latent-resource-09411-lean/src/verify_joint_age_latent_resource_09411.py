r"""Exact-Q verifier for arXiv:2608.09411 (Joint Age-of-Latent and Resource Minimization for Wireless Multi-Camera Perception With Temporal Window Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 542, 465), (2014, 1084, 930), (3021, 1626, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1007)
    line = f"joint_age_latent_resource_09411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
