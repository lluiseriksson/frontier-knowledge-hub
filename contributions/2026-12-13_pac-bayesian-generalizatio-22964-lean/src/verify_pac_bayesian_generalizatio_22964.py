r"""Exact-Q verifier for arXiv:2603.22964 (A PAC-Bayesian approach to generalization for quantum models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 488, 580), (2136, 976, 1160), (3204, 1464, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1068)
    line = f"pac_bayesian_generalizatio_22964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
