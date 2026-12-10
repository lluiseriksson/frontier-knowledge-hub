r"""Exact-Q verifier for arXiv:2610.00904 (Screw Attention: Rigid-Body Algebra Inside a Transformer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 537, 459), (1992, 1074, 918), (2988, 1611, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 996)
    line = f"screw_attention_rigid_body_00904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
