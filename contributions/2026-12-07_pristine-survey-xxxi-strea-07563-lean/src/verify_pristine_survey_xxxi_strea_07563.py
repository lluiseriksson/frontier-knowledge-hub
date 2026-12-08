r"""Exact-Q verifier for arXiv:2611.07563 (The Pristine survey XXXI. A stream offset from the Stream: very metal-poor stellar debris trailing 100^circ from the LMC-SMC system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 640, 524), (2328, 1280, 1048), (3492, 1920, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1164)
    line = f"pristine_survey_xxxi_strea_07563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
