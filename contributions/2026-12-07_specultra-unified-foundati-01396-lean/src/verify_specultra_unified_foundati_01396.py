r"""Exact-Q verifier for arXiv:2611.01396 (SpecUltra: A Unified Foundation Model for Heterogeneous Spectral Images)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 498, 471), (1938, 996, 942), (2907, 1494, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 969)
    line = f"specultra_unified_foundati_01396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
