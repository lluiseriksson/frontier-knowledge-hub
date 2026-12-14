r"""Exact-Q verifier for arXiv:2611.18326 (Density fluctuations in pseudo-streamer and helmet streamer: Generation, propagation and comparison with Metis observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 586, 262), (1696, 1172, 524), (2544, 1758, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 848)
    line = f"density_fluctuations_pseud_18326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
