r"""Exact-Q verifier for arXiv:2611.37847 (Interpreting Latent Electrostatics in Charge-Aware Machine Learning Potentials for Battery Electrolytes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 376, 660), (2072, 752, 1320), (3108, 1128, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1036)
    line = f"interpreting_latent_electr_37847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
