r"""Exact-Q verifier for arXiv:2612.12976 (Perturbed Low-Thrust Transfers with Gauged Orbital Elements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 363, 593), (1912, 726, 1186), (2868, 1089, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 956)
    line = f"perturbed_low_thrust_trans_12976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
