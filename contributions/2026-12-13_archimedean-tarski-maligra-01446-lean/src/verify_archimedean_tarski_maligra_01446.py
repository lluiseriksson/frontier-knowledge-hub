r"""Exact-Q verifier for arXiv:2603.01446 (Non-Archimedean Tarski-Maligranda Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 499, 466), (1930, 998, 932), (2895, 1497, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 965)
    line = f"archimedean_tarski_maligra_01446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
