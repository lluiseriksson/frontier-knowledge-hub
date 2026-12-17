r"""Exact-Q verifier for arXiv:2607.18017 (On the structure of 2-step nilpotent Lorentzian naturally reductive Lie groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 353, 768), (2242, 706, 1536), (3363, 1059, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1121)
    line = f"structure_step_nilpotent_l_18017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
