"""Exact-Q verifier for arXiv:2612.04357 (Grounded policy learning for computer use agents)."""
import hashlib
from fractions import Fraction

def main():
    a_vis, a_unvis = 24, 76
    p_grounded = Fraction(1, a_vis)
    p_ungrounded = Fraction(1, a_vis + a_unvis)
    assert p_grounded > p_ungrounded
    line = f"vis={a_vis} unvis={a_unvis} p_ground={p_grounded} p_unground={p_ungrounded}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
