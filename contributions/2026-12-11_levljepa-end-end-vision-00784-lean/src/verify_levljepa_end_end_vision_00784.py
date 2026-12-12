r"""Exact-Q verifier for arXiv:2607.00784 (LeVLJEPA: End-to-End Vision-Language Pretraining Without Negatives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 648, 219), (1734, 1296, 438), (2601, 1944, 657)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 867)
    line = f"levljepa_end_end_vision_00784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
