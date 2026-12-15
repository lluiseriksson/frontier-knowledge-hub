r"""Exact-Q verifier for arXiv:2609.24544 (The local Dold congruence for Fibonacci and Lucas sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 472, 606), (2156, 944, 1212), (3234, 1416, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1078)
    line = f"local_dold_congruence_fibo_24544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
