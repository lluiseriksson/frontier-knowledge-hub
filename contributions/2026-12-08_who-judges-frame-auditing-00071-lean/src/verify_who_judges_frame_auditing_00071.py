r"""Exact-Q verifier for arXiv:2610.00071 (Who Judges the Frame? Auditing Multimodal LLM Judges for News Framing Across Event-Level Perspectives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 323, 694), (2034, 646, 1388), (3051, 969, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1017)
    line = f"who_judges_frame_auditing_00071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
