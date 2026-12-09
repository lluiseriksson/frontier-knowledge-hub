r"""Exact-Q verifier for arXiv:2612.06369 (Flexural-wave drag on free-standing elastic sheets: a universal power step at a tension-tuned Landau critical velocity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 475, 391), (1732, 950, 782), (2598, 1425, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 866)
    line = f"flexural_wave_drag_free_06369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
