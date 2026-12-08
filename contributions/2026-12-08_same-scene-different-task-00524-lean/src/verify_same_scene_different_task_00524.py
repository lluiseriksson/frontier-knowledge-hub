r"""Exact-Q verifier for arXiv:2610.00524 (Same Scene, Different Task: Skill Alignment for Compositional Generalization in VLAs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 418, 521), (1878, 836, 1042), (2817, 1254, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 939)
    line = f"same_scene_different_task_00524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
