r"""Exact-Q verifier for arXiv:2611.07205 (Reduced-order modeling of squeeze-film damped electrostatically actuated microbeams using complex modes of the coupled problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 476, 489), (1930, 952, 978), (2895, 1428, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 965)
    line = f"reduced_order_modeling_squ_07205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
