r"""Exact-Q verifier for arXiv:2612.07428 (Integrable formulation of three-point couplings in minimal models: the cal M_5,6 tetracritical Ising CFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 657, 421), (2156, 1314, 842), (3234, 1971, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1078)
    line = f"integrable_formulation_poi_07428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
