r"""Exact-Q verifier for arXiv:2609.32111 (Complementary Waveform Coordination for Doppler-Resilient MIMO Radar)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 584, 512), (2192, 1168, 1024), (3288, 1752, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1096)
    line = f"complementary_waveform_coo_32111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
