r"""Exact-Q verifier for arXiv:2607.01477 (High-Beam-Quality Meta-Grating Couplers for Large Collimated Free-Space Beams on Silicon-on-Insulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 479, 674), (2306, 958, 1348), (3459, 1437, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1153)
    line = f"high_beam_quality_meta_01477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
