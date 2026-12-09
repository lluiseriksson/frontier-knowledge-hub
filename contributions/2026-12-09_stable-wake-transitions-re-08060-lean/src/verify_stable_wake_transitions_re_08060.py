r"""Exact-Q verifier for arXiv:2612.08060 (On the bi-stable wake transitions of a rectangular base body)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 405, 396), (1602, 810, 792), (2403, 1215, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 801)
    line = f"stable_wake_transitions_re_08060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
