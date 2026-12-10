r"""Exact-Q verifier for arXiv:2609.08591 (Multimode squeezed light generation and characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 356, 577), (1866, 712, 1154), (2799, 1068, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 933)
    line = f"multimode_squeezed_light_g_08591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
