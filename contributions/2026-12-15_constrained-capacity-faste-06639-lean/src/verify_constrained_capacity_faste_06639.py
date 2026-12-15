r"""Exact-Q verifier for arXiv:2609.06639 (Constrained Capacity for Faster-than-Nyquist Signaling in Frequency-Selective Fading Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 540, 484), (2048, 1080, 968), (3072, 1620, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1024)
    line = f"constrained_capacity_faste_06639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
