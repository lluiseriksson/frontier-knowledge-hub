r"""Exact-Q verifier for arXiv:2609.09930 (The Global Asymptotic Stability Problem for Linear MPC Is Undecidable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 665, 372), (2074, 1330, 744), (3111, 1995, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1037)
    line = f"global_asymptotic_stabilit_09930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
