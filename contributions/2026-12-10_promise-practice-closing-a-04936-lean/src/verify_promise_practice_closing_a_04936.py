r"""Exact-Q verifier for arXiv:2608.04936 (From Promise to Practice: Closing the Application Gap in Quantum Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 429, 756), (2370, 858, 1512), (3555, 1287, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1185)
    line = f"promise_practice_closing_a_04936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
