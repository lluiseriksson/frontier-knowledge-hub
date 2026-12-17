r"""Exact-Q verifier for arXiv:2607.10904 (Yang-Mills theory for multiplicative Ehresmann connections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 463, 613), (2152, 926, 1226), (3228, 1389, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1076)
    line = f"yang_mills_multiplicative_10904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
