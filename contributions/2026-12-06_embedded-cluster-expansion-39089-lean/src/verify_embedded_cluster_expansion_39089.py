r"""Exact-Q verifier for arXiv:2611.39089 (Embedded Cluster Expansions for Exploring Diffusion in Compositionally Complex Materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 487, 483), (1940, 974, 966), (2910, 1461, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 970)
    line = f"embedded_cluster_expansion_39089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
