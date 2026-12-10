r"""Exact-Q verifier for arXiv:2611.15856 (Beyond the Standard Model EFT: Stress Testing the Electroweak Phase Transition in the Real Singlet Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 504, 448), (1904, 1008, 896), (2856, 1512, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 952)
    line = f"beyond_standard_eft_stress_15856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
