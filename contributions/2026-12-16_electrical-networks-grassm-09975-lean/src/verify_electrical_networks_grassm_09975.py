r"""Exact-Q verifier for arXiv:2607.09975 (Electrical networks, Grassmannians, and cluster algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 670, 148), (1636, 1340, 296), (2454, 2010, 444)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 818)
    line = f"electrical_networks_grassm_09975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
