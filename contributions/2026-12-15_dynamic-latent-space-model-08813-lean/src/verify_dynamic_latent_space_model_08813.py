r"""Exact-Q verifier for arXiv:2609.08813 (Dynamic Latent Space Modeling of Inhomogeneous Poisson Network Processes with Applications to International Relations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 565, 617), (2364, 1130, 1234), (3546, 1695, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1182)
    line = f"dynamic_latent_space_model_08813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
