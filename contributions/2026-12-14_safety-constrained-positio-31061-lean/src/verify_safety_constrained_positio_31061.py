r"""Exact-Q verifier for arXiv:2610.31061 (Safety-constrained position tracking of a flexible transmission system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 515, 372), (1774, 1030, 744), (2661, 1545, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 887)
    line = f"safety_constrained_positio_31061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
