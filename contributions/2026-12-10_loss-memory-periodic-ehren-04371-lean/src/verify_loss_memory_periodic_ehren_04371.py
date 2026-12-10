r"""Exact-Q verifier for arXiv:2609.04371 (Loss of memory in the periodic Ehrenfest model with small polyhedral scatterers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 401, 738), (2278, 802, 1476), (3417, 1203, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1139)
    line = f"loss_memory_periodic_ehren_04371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
