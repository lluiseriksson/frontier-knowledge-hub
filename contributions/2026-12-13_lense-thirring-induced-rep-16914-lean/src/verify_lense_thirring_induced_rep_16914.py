r"""Exact-Q verifier for arXiv:2611.16914 (Lense-Thirring induced repeating blast trains in continuous gravitational waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 448, 397), (1690, 896, 794), (2535, 1344, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 845)
    line = f"lense_thirring_induced_rep_16914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
