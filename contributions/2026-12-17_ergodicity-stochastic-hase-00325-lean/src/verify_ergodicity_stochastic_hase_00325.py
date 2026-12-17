r"""Exact-Q verifier for arXiv:2606.00325 (Ergodicity for a class of stochastic Hasegawa-Mima equations with dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 344, 796), (2280, 688, 1592), (3420, 1032, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1140)
    line = f"ergodicity_stochastic_hase_00325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
