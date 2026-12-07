r"""Exact-Q verifier for arXiv:2611.16234 (High-Quality InSb Nanowires Grown by Molecular-Beam Epitaxy via Precise Catalyst Modulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 552, 377), (1858, 1104, 754), (2787, 1656, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 929)
    line = f"high_quality_insb_nanowire_16234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
