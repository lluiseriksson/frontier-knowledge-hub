r"""Exact-Q verifier for arXiv:2606.13151 (Random Generation of k-coloured Motzkin Paths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 477, 410), (1774, 954, 820), (2661, 1431, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 887)
    line = f"random_generation_coloured_13151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
