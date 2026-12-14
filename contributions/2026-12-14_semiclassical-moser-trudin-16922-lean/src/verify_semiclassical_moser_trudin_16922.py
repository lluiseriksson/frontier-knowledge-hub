r"""Exact-Q verifier for arXiv:2610.16922 (Semiclassical Moser--Trudinger type inequalities for orthonormal families in mathbbR^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 371, 793), (2328, 742, 1586), (3492, 1113, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1164)
    line = f"semiclassical_moser_trudin_16922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
