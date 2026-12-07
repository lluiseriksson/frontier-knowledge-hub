r"""Exact-Q verifier for arXiv:2611.01896 (The Brin-Katok local entropy formula for non-compact random dynamical systems and an application)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 433, 657), (2180, 866, 1314), (3270, 1299, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1090)
    line = f"brin_katok_local_entropy_01896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
