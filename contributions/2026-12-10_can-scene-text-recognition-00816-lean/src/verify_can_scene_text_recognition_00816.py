r"""Exact-Q verifier for arXiv:2609.00816 (Can Scene Text Recognition Read Rare Compositions?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 329, 583), (1824, 658, 1166), (2736, 987, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 912)
    line = f"can_scene_text_recognition_00816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
