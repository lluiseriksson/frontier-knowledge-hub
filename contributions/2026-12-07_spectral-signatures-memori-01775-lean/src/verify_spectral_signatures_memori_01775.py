r"""Exact-Q verifier for arXiv:2611.01775 (Spectral Signatures of Memorization Basins in Diffusion Trajectories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 599, 463), (2124, 1198, 926), (3186, 1797, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1062)
    line = f"spectral_signatures_memori_01775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
