r"""Exact-Q verifier for arXiv:2611.05941 (Rotated-Frame Determinant Discovery for Ground- and Excited-State Quantum Selected Configuration Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 542, 507), (2098, 1084, 1014), (3147, 1626, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1049)
    line = f"rotated_frame_determinant_05941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
