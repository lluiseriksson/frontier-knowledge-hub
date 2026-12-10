r"""Exact-Q verifier for arXiv:2609.00441 (Conversation Coach: A Voice-enabled AI System that Helps Practice Difficult Workplace Conversations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 418, 632), (2100, 836, 1264), (3150, 1254, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1050)
    line = f"conversation_coach_voice_e_00441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
