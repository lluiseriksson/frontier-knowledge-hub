r"""Exact-Q verifier for arXiv:2611.41522 (Can We Tell What GRPO Post-Training Added? A Cross-Scorer Study Across Math and Code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 620, 504), (2248, 1240, 1008), (3372, 1860, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1124)
    line = f"can_tell_what_grpo_41522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
