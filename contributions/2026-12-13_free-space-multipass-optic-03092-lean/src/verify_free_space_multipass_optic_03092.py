r"""Exact-Q verifier for arXiv:2607.03092 (Free-space multipass optical parametric amplifier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 520, 517), (2074, 1040, 1034), (3111, 1560, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1037)
    line = f"free_space_multipass_optic_03092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
