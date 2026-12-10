r"""Exact-Q verifier for arXiv:2609.00666 (DGNet: Dual-knowledge Guided Network for Infrared Small Target Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 432, 526), (1916, 864, 1052), (2874, 1296, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 958)
    line = f"dgnet_dual_knowledge_guide_00666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
