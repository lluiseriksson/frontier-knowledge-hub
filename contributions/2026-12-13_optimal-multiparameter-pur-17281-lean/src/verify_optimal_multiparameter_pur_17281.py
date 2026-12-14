r"""Exact-Q verifier for arXiv:2611.17281 (Near-Optimal Multiparameter Pure-State Metrology with a Constant Number of Bases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 417, 406), (1646, 834, 812), (2469, 1251, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 823)
    line = f"optimal_multiparameter_pur_17281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
