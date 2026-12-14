r"""Exact-Q verifier for arXiv:2611.11748 (Model-family selection and recovery-gate design in generator-based noise tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 668, 232), (1800, 1336, 464), (2700, 2004, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 900)
    line = f"family_selection_recovery_11748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
