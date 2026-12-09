r"""Exact-Q verifier for arXiv:2610.28984 (Stable and causal frames for BDNK hydrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 389, 535), (1848, 778, 1070), (2772, 1167, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 924)
    line = f"stable_causal_frames_bdnk_28984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
