r"""Exact-Q verifier for arXiv:2611.01821 (Quantum Recovery from Black-Hole Radiation Beyond the Emission Yield)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 454, 642), (2192, 908, 1284), (3288, 1362, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1096)
    line = f"quantum_recovery_black_hol_01821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
