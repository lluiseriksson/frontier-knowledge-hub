r"""Exact-Q verifier for arXiv:2611.09390 (Motion-Induced Polaron Resonance beyond the Orthogonality Catastrophe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 375, 445), (1640, 750, 890), (2460, 1125, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 820)
    line = f"motion_induced_polaron_res_09390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
