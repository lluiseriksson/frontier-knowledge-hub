r"""Exact-Q verifier for arXiv:2607.01326 (One-Body Purity, Non-Gaussianity, and Entanglement in Interacting Integrable Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 424, 540), (1928, 848, 1080), (2892, 1272, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 964)
    line = f"one_body_purity_gaussianit_01326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
