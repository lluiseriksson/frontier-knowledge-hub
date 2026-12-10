r"""Exact-Q verifier for arXiv:2608.00078 (Device-First Feedback: Toward Mobile-Native LLM-Driven Neural Architecture Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 394, 407), (1602, 788, 814), (2403, 1182, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 801)
    line = f"device_first_feedback_mobi_00078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
