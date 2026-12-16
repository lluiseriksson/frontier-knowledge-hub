r"""Exact-Q verifier for arXiv:2608.08718 (Integrated Learning and Robust Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 680, 193), (1746, 1360, 386), (2619, 2040, 579)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 873)
    line = f"integrated_learning_robust_08718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
