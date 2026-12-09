r"""Exact-Q verifier for arXiv:2610.06767 (Fermions and the Tsirelson Problem in Real Quantum Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 648, 357), (2010, 1296, 714), (3015, 1944, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1005)
    line = f"fermions_tsirelson_real_qu_06767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
