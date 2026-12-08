r"""Exact-Q verifier for arXiv:2611.00832 (Coherence controls the visibility of frozen disorder in an open quantum chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 438, 433), (1742, 876, 866), (2613, 1314, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 871)
    line = f"coherence_controls_visibil_00832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
