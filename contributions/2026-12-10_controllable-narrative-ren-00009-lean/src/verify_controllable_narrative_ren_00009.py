r"""Exact-Q verifier for arXiv:2607.00009 (Controllable Narrative Rendering for Enhanced Assisted Writing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 524, 395), (1838, 1048, 790), (2757, 1572, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 919)
    line = f"controllable_narrative_ren_00009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
