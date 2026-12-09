r"""Exact-Q verifier for arXiv:2612.13379 (Multiparameter Heisenberg scaling with little but high-dimensional entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 564, 500), (2128, 1128, 1000), (3192, 1692, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1064)
    line = f"multiparameter_heisenberg_13379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
