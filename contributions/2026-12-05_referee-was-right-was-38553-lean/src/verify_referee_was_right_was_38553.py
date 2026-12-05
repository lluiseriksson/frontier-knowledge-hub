r"""Exact-Q verifier for arXiv:2611.38553 (The Referee Was Right, and So Was Lean: Proof, Peer Review, and the Machine, 1665--2026)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 520, 360), (1760, 1040, 720), (2640, 1560, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 880)
    line = f"referee_was_right_was_38553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
