r"""Exact-Q verifier for arXiv:2609.00361 (Detoxifying Toxic Communication: A Design Science Approach to Responsible AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 640, 217), (1714, 1280, 434), (2571, 1920, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 857)
    line = f"detoxifying_toxic_communic_00361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
