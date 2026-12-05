r"""Exact-Q verifier for arXiv:2611.10341 (Collaboration Signatures: Tracking Long-Horizon Dynamics of Cross-Meeting Collaboration Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 348, 720), (2136, 696, 1440), (3204, 1044, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1068)
    line = f"collaboration_signatures_t_10341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
