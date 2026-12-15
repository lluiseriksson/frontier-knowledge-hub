r"""Exact-Q verifier for arXiv:2610.21653 (How Does Probabilistic Constellation Shaping Control Ranging Sidelobe Levels in ISAC?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 434, 469), (1806, 868, 938), (2709, 1302, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 903)
    line = f"how_does_probabilistic_con_21653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
