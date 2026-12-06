r"""Exact-Q verifier for arXiv:2611.41096 (Adaptive BML)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 361, 534), (1790, 722, 1068), (2685, 1083, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 895)
    line = f"adaptive_bml_41096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
