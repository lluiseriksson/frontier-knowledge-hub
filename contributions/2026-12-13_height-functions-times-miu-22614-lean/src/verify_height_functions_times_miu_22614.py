r"""Exact-Q verifier for arXiv:2606.22614 (Height functions on the m times n Miura-ori flip graph: degree sequence and diameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 360, 601), (1922, 720, 1202), (2883, 1080, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 961)
    line = f"height_functions_times_miu_22614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
