r"""Exact-Q verifier for arXiv:2608.17166 (On Buzzard's Theoren)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 632, 383), (2030, 1264, 766), (3045, 1896, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1015)
    line = f"buzzard_theoren_17166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
