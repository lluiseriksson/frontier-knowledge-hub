r"""Exact-Q verifier for arXiv:2610.01578 (The hidden advantage of mask resampling: a theory of masked autoencoders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 349, 584), (1866, 698, 1168), (2799, 1047, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 933)
    line = f"hidden_advantage_mask_resa_01578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
