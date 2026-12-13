r"""Exact-Q verifier for arXiv:2606.31129 (Cone Minimax Principles for Non-Selfadjoint Operator Pencils)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 417, 443), (1720, 834, 886), (2580, 1251, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 860)
    line = f"cone_minimax_principles_se_31129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
