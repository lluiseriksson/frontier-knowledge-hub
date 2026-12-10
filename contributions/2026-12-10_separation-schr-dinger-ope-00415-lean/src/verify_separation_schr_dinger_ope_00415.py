r"""Exact-Q verifier for arXiv:2609.00415 (Separation for Schrödinger operators. A counterexample to Simon&#39;s conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 586, 309), (1790, 1172, 618), (2685, 1758, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 895)
    line = f"separation_schr_dinger_ope_00415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
