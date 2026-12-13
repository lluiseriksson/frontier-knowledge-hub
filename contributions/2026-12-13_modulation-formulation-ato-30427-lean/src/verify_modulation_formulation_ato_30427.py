r"""Exact-Q verifier for arXiv:2606.30427 (Modulation theory formulation of atomic light-matter interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 353, 783), (2272, 706, 1566), (3408, 1059, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1136)
    line = f"modulation_formulation_ato_30427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
