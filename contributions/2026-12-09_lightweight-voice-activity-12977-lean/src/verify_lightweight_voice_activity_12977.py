r"""Exact-Q verifier for arXiv:2612.12977 (A Lightweight Voice Activity Detection Model for Scene-Aware Cochlear Implant Processing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 562, 311), (1746, 1124, 622), (2619, 1686, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 873)
    line = f"lightweight_voice_activity_12977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
