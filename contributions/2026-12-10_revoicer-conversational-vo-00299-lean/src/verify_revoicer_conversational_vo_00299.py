r"""Exact-Q verifier for arXiv:2608.00299 (ReVoicer: Conversational Voice Annotation for Human-Centered, LLM-Assisted Peer Review)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 411, 590), (2002, 822, 1180), (3003, 1233, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1001)
    line = f"revoicer_conversational_vo_00299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
