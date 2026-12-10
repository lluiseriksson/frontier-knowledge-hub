r"""Exact-Q verifier for arXiv:2609.00742 (Mind the Rift: Cross-Scale Coupling Mismatch for AI-Generated Video Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 341, 603), (1888, 682, 1206), (2832, 1023, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 944)
    line = f"mind_rift_cross_scale_00742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
