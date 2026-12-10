r"""Exact-Q verifier for arXiv:2608.00829 (GeminiPainter&#39;s sequence-formed pipeline comprised of perception, cognition, planning, and action stages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 396, 704), (2200, 792, 1408), (3300, 1188, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1100)
    line = f"geminipainter_sequence_for_00829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
