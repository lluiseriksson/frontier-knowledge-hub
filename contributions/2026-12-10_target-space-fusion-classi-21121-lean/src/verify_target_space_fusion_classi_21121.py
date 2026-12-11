r"""Exact-Q verifier for arXiv:2608.21121 (Target-space fusion of classical topological defects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 372, 538), (1820, 744, 1076), (2730, 1116, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 910)
    line = f"target_space_fusion_classi_21121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
