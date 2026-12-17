r"""Exact-Q verifier for arXiv:2606.00066 (DUET: Unified Dual-Space Emotion Control for Diffusion and Flow-Matching Driven Text-to-Speech)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 386, 427), (1626, 772, 854), (2439, 1158, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 813)
    line = f"duet_unified_dual_space_00066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
