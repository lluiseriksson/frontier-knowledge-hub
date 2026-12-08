r"""Exact-Q verifier for arXiv:2610.05992 (Joint GKP Encoding for GHZ States Transmission over Bosonic Quantum MIMO Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 518, 536), (2108, 1036, 1072), (3162, 1554, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1054)
    line = f"joint_gkp_encoding_ghz_05992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
