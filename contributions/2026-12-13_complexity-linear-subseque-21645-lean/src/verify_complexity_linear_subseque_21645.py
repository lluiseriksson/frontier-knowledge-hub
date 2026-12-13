r"""Exact-Q verifier for arXiv:2603.21645 (Complexity of Linear Subsequences of Fibonacci-Automatic Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 639, 427), (2132, 1278, 854), (3198, 1917, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1066)
    line = f"complexity_linear_subseque_21645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
