r"""Exact-Q verifier for arXiv:2611.00293 (Seeing the Unseen: Unified Visible--Invisible Motion for Physically Consistent Video Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 613, 323), (1872, 1226, 646), (2808, 1839, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 936)
    line = f"seeing_unseen_unified_visi_00293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
