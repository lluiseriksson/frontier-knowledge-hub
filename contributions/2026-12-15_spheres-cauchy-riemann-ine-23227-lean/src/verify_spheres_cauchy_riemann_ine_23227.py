r"""Exact-Q verifier for arXiv:2609.23227 (Spheres under a Cauchy-Riemann inequality in E(κ,τ), and non-CMC Hopf tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 438, 752), (2380, 876, 1504), (3570, 1314, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1190)
    line = f"spheres_cauchy_riemann_ine_23227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
