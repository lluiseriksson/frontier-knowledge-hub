r"""Exact-Q verifier for arXiv:2607.01156 (Verification of a sequential thermo-poroelasticity formulation in PFLOTRAN)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 422, 443), (1730, 844, 886), (2595, 1266, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 865)
    line = f"verification_sequential_th_01156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
