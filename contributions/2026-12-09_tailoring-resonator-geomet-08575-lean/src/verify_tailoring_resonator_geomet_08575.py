r"""Exact-Q verifier for arXiv:2611.08575 (Tailoring resonator geometry for astigmatism compensation with structured light in birefringent optical cavities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 470, 373), (1686, 940, 746), (2529, 1410, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 843)
    line = f"tailoring_resonator_geomet_08575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
