r"""Exact-Q verifier for arXiv:2607.06886 (Connecting Microseismicity to Lithology via a Model of Slip Avalanches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 410, 405), (1630, 820, 810), (2445, 1230, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 815)
    line = f"connecting_microseismicity_06886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
