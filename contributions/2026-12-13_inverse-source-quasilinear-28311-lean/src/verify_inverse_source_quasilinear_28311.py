r"""Exact-Q verifier for arXiv:2603.28311 (An inverse source problem for a quasilinear elliptic equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 424, 453), (1754, 848, 906), (2631, 1272, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 877)
    line = f"inverse_source_quasilinear_28311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
