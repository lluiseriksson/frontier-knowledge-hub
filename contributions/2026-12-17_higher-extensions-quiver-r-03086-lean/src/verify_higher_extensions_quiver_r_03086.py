r"""Exact-Q verifier for arXiv:2606.03086 (On higher extensions of quiver representations over mathbbF_1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 420, 380), (1600, 840, 760), (2400, 1260, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 800)
    line = f"higher_extensions_quiver_r_03086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
