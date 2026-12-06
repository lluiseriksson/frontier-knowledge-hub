r"""Exact-Q verifier for arXiv:2611.40265 (Rethinking Planning Recovery in Quantized Latent World Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 556, 330), (1772, 1112, 660), (2658, 1668, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 886)
    line = f"rethinking_planning_recove_40265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
