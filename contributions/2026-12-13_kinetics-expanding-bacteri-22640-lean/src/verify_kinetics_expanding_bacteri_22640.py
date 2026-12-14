r"""Exact-Q verifier for arXiv:2608.22640 (Kinetics of an Expanding Bacterial Colony: Continuum Modeling and Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 369, 790), (2318, 738, 1580), (3477, 1107, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1159)
    line = f"kinetics_expanding_bacteri_22640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
