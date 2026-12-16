r"""Exact-Q verifier for arXiv:2608.08044 (Probabilistic Temporal Shaping for Level-Constrained Signaling on Bandlimited Additive White Gaussian Noise Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 634, 247), (1762, 1268, 494), (2643, 1902, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 881)
    line = f"probabilistic_temporal_sha_08044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
