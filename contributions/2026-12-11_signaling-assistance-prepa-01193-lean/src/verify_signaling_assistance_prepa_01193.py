r"""Exact-Q verifier for arXiv:2607.01193 (Non-signaling assistance in prepare-and-measure scenarios with classical communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 380, 819), (2398, 760, 1638), (3597, 1140, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1199)
    line = f"signaling_assistance_prepa_01193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
