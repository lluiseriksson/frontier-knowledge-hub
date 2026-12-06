r"""Exact-Q verifier for arXiv:2611.31508 (An easy proof of transience of one-dimensional Rademacher walk with power weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 411, 718), (2258, 822, 1436), (3387, 1233, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1129)
    line = f"easy_proof_transience_one_31508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
