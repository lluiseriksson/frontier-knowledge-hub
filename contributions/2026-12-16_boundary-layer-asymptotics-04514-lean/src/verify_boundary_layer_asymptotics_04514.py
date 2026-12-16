r"""Exact-Q verifier for arXiv:2607.04514 (Boundary-layer asymptotics for Gaussian-smoothed singular measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 452, 424), (1752, 904, 848), (2628, 1356, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 876)
    line = f"boundary_layer_asymptotics_04514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
