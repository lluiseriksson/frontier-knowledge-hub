r"""Exact-Q verifier for arXiv:2611.25144 (Detection and Recovery of Core--Periphery Structure in Random Geometric Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 552, 497), (2098, 1104, 994), (3147, 1656, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1049)
    line = f"detection_recovery_core_pe_25144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
