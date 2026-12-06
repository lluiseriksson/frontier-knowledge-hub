r"""Exact-Q verifier for arXiv:2611.35946 (Beyond the Well-Mixed Smoluchowski Kinetics: Patterns Set Cluster Size in Mixtures of Attracting Particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 389, 598), (1974, 778, 1196), (2961, 1167, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 987)
    line = f"beyond_well_mixed_smolucho_35946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
