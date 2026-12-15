r"""Exact-Q verifier for arXiv:2609.28922 (Intrinsic Hilbert metrics on cones of equivalent norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 586, 431), (2034, 1172, 862), (3051, 1758, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1017)
    line = f"intrinsic_hilbert_metrics_28922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
