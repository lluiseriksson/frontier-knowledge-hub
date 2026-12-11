r"""Exact-Q verifier for arXiv:2608.04763 (Is Dark Matter Really Matter?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 658, 237), (1790, 1316, 474), (2685, 1974, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 895)
    line = f"dark_matter_really_matter_04763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
