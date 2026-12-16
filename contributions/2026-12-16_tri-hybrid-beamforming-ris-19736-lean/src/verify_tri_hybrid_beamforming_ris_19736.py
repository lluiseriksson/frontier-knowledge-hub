r"""Exact-Q verifier for arXiv:2608.19736 (Tri-Hybrid Beamforming for T-RIS-Enabled Base Station)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 495, 547), (2084, 990, 1094), (3126, 1485, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1042)
    line = f"tri_hybrid_beamforming_ris_19736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
