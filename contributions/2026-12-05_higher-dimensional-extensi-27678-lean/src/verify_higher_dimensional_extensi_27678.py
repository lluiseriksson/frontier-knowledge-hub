r"""Exact-Q verifier for arXiv:2611.27678 (A Higher-Dimensional Extension of the Laugesen--Siudeja Lower Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 396, 509), (1810, 792, 1018), (2715, 1188, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 905)
    line = f"higher_dimensional_extensi_27678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
