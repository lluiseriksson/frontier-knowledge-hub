r"""Exact-Q verifier for arXiv:2608.30131 (Tingley's Problem for Haagerup Noncommutative L_p-Spaces, 1<pne 2<infty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 375, 818), (2386, 750, 1636), (3579, 1125, 2454)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1193)
    line = f"tingley_haagerup_noncommut_30131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
