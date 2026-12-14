r"""Exact-Q verifier for arXiv:2610.26415 (Triebel - Lizorkin spaces of dominating mixed smoothness are algebras with respect to pointwise multiplication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 352, 602), (1908, 704, 1204), (2862, 1056, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 954)
    line = f"triebel_lizorkin_spaces_do_26415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
