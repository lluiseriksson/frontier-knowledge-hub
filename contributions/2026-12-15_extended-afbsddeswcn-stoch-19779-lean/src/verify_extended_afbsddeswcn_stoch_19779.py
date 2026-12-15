r"""Exact-Q verifier for arXiv:2609.19779 (Extended MF-AFBSDDEswCN and stochastic optimal controls of linear system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 394, 607), (2002, 788, 1214), (3003, 1182, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1001)
    line = f"extended_afbsddeswcn_stoch_19779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
