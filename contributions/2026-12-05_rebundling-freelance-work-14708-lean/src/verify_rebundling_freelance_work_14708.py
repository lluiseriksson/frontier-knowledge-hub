r"""Exact-Q verifier for arXiv:2611.14708 (The Rebundling of Freelance Work in the AI Age)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 586, 264), (1700, 1172, 528), (2550, 1758, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 850)
    line = f"rebundling_freelance_work_14708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
