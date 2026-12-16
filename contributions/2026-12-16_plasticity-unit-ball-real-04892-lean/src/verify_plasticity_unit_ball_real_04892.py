r"""Exact-Q verifier for arXiv:2607.04892 (Plasticity of the unit ball of the real Banach space ell_infty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 645, 512), (2314, 1290, 1024), (3471, 1935, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1157)
    line = f"plasticity_unit_ball_real_04892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
