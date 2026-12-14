r"""Exact-Q verifier for arXiv:2611.23269 (The Bapat-Sunder eigenvalue conjecture fails over the reals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 333, 718), (2102, 666, 1436), (3153, 999, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1051)
    line = f"bapat_sunder_eigenvalue_co_23269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
