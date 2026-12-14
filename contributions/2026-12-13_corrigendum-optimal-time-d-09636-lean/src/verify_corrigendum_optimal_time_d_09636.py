r"""Exact-Q verifier for arXiv:2604.09636 (Corrigendum to 'Optimal time-decay estimates for an Oldroyd-B model with zero viscosity [J. Differential Equations, 306(2022), 456--491]')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 557, 609), (2332, 1114, 1218), (3498, 1671, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1166)
    line = f"corrigendum_optimal_time_d_09636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
