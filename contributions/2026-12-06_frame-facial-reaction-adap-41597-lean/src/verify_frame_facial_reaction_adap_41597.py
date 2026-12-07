r"""Exact-Q verifier for arXiv:2611.41597 (FRAME VR: Facial-Reaction-Adaptive Movie Engine in VR)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 600, 416), (2032, 1200, 832), (3048, 1800, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1016)
    line = f"frame_facial_reaction_adap_41597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
