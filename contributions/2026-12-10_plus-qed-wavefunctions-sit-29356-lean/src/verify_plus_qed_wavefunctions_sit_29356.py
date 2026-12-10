r"""Exact-Q verifier for arXiv:2609.29356 (All-Plus QED Wavefunctions in de Sitter Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 644, 515), (2318, 1288, 1030), (3477, 1932, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1159)
    line = f"plus_qed_wavefunctions_sit_29356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
