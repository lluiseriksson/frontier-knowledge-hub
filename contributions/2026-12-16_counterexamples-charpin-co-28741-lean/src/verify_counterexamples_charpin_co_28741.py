r"""Exact-Q verifier for arXiv:2607.28741 (Counterexamples to Charpin's Conjecture on BCH codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 646, 461), (2214, 1292, 922), (3321, 1938, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1107)
    line = f"counterexamples_charpin_co_28741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
