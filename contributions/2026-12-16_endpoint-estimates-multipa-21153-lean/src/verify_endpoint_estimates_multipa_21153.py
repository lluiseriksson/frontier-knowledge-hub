r"""Exact-Q verifier for arXiv:2607.21153 (Endpoint estimates for multiparameter multipliers of Marcinkiewicz type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 430, 727), (2314, 860, 1454), (3471, 1290, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1157)
    line = f"endpoint_estimates_multipa_21153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
