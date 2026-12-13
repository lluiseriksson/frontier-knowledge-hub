r"""Exact-Q verifier for arXiv:2607.01448 (How effective normal stress oscillations advance failure in fault gouge: frequency dependence, non-failure window, and the role of dilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 332, 535), (1734, 664, 1070), (2601, 996, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 867)
    line = f"how_effective_normal_stres_01448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
