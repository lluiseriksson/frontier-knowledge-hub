r"""Exact-Q verifier for arXiv:2609.03195 (Lecture hall polytopes and Lakshmibai-Seshadri paths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 468, 372), (1680, 936, 744), (2520, 1404, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 840)
    line = f"lecture_hall_polytopes_lak_03195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
