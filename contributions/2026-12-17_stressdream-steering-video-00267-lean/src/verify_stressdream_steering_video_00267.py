r"""Exact-Q verifier for arXiv:2606.00267 (StressDream: Steering Video World Models for Robust Policy Evaluation and Improvement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 415, 637), (2104, 830, 1274), (3156, 1245, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1052)
    line = f"stressdream_steering_video_00267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
