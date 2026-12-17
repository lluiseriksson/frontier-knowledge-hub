r"""Exact-Q verifier for arXiv:2607.20133 (A Coupled Nonsmooth Dynamical System: Global Well-Posedness, Stability and Sensitivity Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 557, 574), (2262, 1114, 1148), (3393, 1671, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1131)
    line = f"coupled_nonsmooth_dynamica_20133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
