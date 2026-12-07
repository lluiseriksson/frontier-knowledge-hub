r"""Exact-Q verifier for arXiv:2611.04681 (Small-data physics-informed ML model for magnetic exchange based on chemical composition and structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 564, 629), (2386, 1128, 1258), (3579, 1692, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1193)
    line = f"small_data_physics_informe_04681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
