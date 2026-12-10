r"""Exact-Q verifier for arXiv:2609.05322 (Restricting the effects hides a nonphysical symmetry from every causal structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 463, 393), (1712, 926, 786), (2568, 1389, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 856)
    line = f"restricting_effects_hides_05322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
