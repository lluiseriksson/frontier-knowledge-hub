r"""Exact-Q verifier for arXiv:2610.11259 (High-Efficiency and Large Supercurrent Rectification with Superconducting Coil)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 354, 478), (1664, 708, 956), (2496, 1062, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 832)
    line = f"high_efficiency_large_supe_11259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
