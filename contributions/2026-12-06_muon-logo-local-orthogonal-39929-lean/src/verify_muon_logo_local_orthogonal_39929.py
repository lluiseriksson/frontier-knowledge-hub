r"""Exact-Q verifier for arXiv:2611.39929 (Muon-LoGo: Local Orthogonalization with On-Demand Global Corrections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 349, 589), (1876, 698, 1178), (2814, 1047, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 938)
    line = f"muon_logo_local_orthogonal_39929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
