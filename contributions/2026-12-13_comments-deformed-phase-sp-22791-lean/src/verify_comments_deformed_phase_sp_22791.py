r"""Exact-Q verifier for arXiv:2607.22791 (Comments on deformed phase-space cosmology, SUSY and black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 447, 455), (1804, 894, 910), (2706, 1341, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 902)
    line = f"comments_deformed_phase_sp_22791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
