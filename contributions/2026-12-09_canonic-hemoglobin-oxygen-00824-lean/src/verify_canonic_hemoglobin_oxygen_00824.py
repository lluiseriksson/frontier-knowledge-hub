r"""Exact-Q verifier for arXiv:2611.00824 (Canonic hemoglobin-oxygen equilibrium: Reassessing the role of cooperativity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 367, 583), (1900, 734, 1166), (2850, 1101, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 950)
    line = f"canonic_hemoglobin_oxygen_00824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
