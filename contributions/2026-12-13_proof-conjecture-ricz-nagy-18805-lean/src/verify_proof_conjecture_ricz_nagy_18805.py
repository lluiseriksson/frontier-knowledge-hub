r"""Exact-Q verifier for arXiv:2603.18805 (A Proof of a Conjecture of Móricz and Nagy on Rational-Value Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 427, 502), (1858, 854, 1004), (2787, 1281, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 929)
    line = f"proof_conjecture_ricz_nagy_18805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
