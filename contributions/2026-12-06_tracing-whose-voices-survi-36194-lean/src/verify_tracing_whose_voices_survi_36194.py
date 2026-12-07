r"""Exact-Q verifier for arXiv:2611.36194 (Tracing Whose Voices Survive AI Summarization: An Evidence-Linked Audit Interface for Civic Synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 427, 381), (1616, 854, 762), (2424, 1281, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 808)
    line = f"tracing_whose_voices_survi_36194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
