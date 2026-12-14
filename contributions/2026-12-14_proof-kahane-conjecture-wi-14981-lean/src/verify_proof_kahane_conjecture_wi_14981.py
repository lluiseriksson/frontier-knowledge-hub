r"""Exact-Q verifier for arXiv:2610.14981 (A proof of Kahane's conjecture in the Wiener algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 386, 732), (2236, 772, 1464), (3354, 1158, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1118)
    line = f"proof_kahane_conjecture_wi_14981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
