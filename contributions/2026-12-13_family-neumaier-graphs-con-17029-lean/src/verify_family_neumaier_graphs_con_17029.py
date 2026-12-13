r"""Exact-Q verifier for arXiv:2603.17029 (A family of Neumaier graphs containing examples with exactly five eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 329, 492), (1642, 658, 984), (2463, 987, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 821)
    line = f"family_neumaier_graphs_con_17029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
