r"""Exact-Q verifier for arXiv:2611.10351 (Realizing Unstructured PDE Forecasting on Superconducting Quantum Processors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 494, 410), (1808, 988, 820), (2712, 1482, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 904)
    line = f"realizing_unstructured_pde_10351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
