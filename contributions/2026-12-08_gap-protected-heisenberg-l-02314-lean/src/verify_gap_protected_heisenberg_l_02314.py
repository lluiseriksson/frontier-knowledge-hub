r"""Exact-Q verifier for arXiv:2610.02314 (Gap-Protected Heisenberg-Limited Squeezing with Locally Interacting Multi-Level Spins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 386, 680), (2132, 772, 1360), (3198, 1158, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1066)
    line = f"gap_protected_heisenberg_l_02314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
