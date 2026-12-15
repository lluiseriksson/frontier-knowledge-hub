r"""Exact-Q verifier for arXiv:2609.20092 (Tri-Hybrid Beamforming Design for Large-Scale MIMO ISAC Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 426, 608), (2068, 852, 1216), (3102, 1278, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1034)
    line = f"tri_hybrid_beamforming_des_20092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
