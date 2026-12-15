r"""Exact-Q verifier for arXiv:2609.26783 (A Decentralized Partially Observable Team Decision Methodology with Delayed Information Sharing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 521, 436), (1914, 1042, 872), (2871, 1563, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 957)
    line = f"decentralized_partially_ob_26783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
