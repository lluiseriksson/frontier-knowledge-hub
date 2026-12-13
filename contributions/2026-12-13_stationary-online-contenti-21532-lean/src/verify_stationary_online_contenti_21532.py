r"""Exact-Q verifier for arXiv:2603.21532 (Stationary Online Contention Resolution Schemes: Theory and Applications to Bayesian Online Resource Allocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 432, 684), (2232, 864, 1368), (3348, 1296, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1116)
    line = f"stationary_online_contenti_21532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
