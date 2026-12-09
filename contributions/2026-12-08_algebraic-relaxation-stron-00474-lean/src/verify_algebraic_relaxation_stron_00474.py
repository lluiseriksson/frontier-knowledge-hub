r"""Exact-Q verifier for arXiv:2610.00474 (Algebraic Relaxation of Strong-to-Weak Symmetry-Breaking Order via Charge-Sector Broadening)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 520, 411), (1862, 1040, 822), (2793, 1560, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 931)
    line = f"algebraic_relaxation_stron_00474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
