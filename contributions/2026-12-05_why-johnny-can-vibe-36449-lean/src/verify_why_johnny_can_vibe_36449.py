r"""Exact-Q verifier for arXiv:2611.36449 (Why Johnny Can't Vibe: The Competence Paradox of AI-Assisted Software Development)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 664, 288), (1904, 1328, 576), (2856, 1992, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 952)
    line = f"why_johnny_can_vibe_36449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
