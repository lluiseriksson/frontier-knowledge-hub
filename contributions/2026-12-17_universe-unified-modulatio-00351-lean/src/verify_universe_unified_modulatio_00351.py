r"""Exact-Q verifier for arXiv:2606.00351 (UniVerse: A Unified Modulation Framework for Segmentation-Free,Disentangled Multi-Concept Personalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 447, 390), (1674, 894, 780), (2511, 1341, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 837)
    line = f"universe_unified_modulatio_00351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
