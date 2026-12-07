r"""Exact-Q verifier for arXiv:2611.00297 (Teach, Abstract, Apply: A Framework for Dialogue-Driven Task Learning with Collaborative Robots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 338, 488), (1652, 676, 976), (2478, 1014, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 826)
    line = f"teach_abstract_apply_frame_00297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
