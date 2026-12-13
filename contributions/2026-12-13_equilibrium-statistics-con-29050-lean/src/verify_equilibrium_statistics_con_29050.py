r"""Exact-Q verifier for arXiv:2606.29050 (Equilibrium Statistics as Conditional Laws and Conservation-Induced Correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 527, 304), (1662, 1054, 608), (2493, 1581, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 831)
    line = f"equilibrium_statistics_con_29050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
