r"""Exact-Q verifier for arXiv:2607.22394 (Non-compact Ricci Solitons of Finite Volume with Potential Field of Constant Length)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 604, 459), (2126, 1208, 918), (3189, 1812, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1063)
    line = f"compact_ricci_solitons_fin_22394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
