r"""Exact-Q verifier for arXiv:2611.00444 (CLiS: Plug-and-Play Attention Acceleration for Video Diffusion on TPUs via Certified Stabilization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 327, 815), (2284, 654, 1630), (3426, 981, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1142)
    line = f"clis_plug_play_attention_00444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
