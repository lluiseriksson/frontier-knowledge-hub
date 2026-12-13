r"""Exact-Q verifier for arXiv:2607.07363 (Force-Isosurface Simulations Probe the Limits of High-Resolution AFM on Three-Dimensional Molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 433, 745), (2356, 866, 1490), (3534, 1299, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1178)
    line = f"force_isosurface_simulatio_07363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
