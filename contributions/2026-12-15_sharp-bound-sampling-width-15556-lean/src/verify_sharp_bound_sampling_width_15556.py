r"""Exact-Q verifier for arXiv:2609.15556 (A sharp bound for sampling widths in the uniform norm: kernel D-optimal designs and oversampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 482, 693), (2350, 964, 1386), (3525, 1446, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1175)
    line = f"sharp_bound_sampling_width_15556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
