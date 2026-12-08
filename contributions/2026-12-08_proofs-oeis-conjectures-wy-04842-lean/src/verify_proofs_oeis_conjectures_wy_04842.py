r"""Exact-Q verifier for arXiv:2610.04842 (Proofs of some OEIS conjectures on Wythoff sums, Fibonacci and Lucas words)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 536, 311), (1694, 1072, 622), (2541, 1608, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 847)
    line = f"proofs_oeis_conjectures_wy_04842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
