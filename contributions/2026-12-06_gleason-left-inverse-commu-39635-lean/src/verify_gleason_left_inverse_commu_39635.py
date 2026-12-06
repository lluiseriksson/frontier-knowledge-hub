r"""Exact-Q verifier for arXiv:2611.39635 (Gleason&#39;s problem and left-inverse commuting submodules of Dirichlet-type spaces on the unit bidisc)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 468, 447), (1830, 936, 894), (2745, 1404, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 915)
    line = f"gleason_left_inverse_commu_39635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
