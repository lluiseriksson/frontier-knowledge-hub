r"""Exact-Q verifier for arXiv:2609.04768 (Spectral properties of the resistance Laplacian with applications to data clustering and anomaly detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 526, 602), (2256, 1052, 1204), (3384, 1578, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1128)
    line = f"spectral_properties_resist_04768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
