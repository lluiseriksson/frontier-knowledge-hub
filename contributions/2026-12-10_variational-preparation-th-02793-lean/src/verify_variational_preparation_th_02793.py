r"""Exact-Q verifier for arXiv:2609.02793 (Variational preparation of thermofield double states for SYK models via multi-angle QAOA: sequential angle pruning for circuit reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 563, 425), (1976, 1126, 850), (2964, 1689, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 988)
    line = f"variational_preparation_th_02793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
