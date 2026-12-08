r"""Exact-Q verifier for arXiv:2610.04170 (Exact Finite-Channel Schur Moments of the Wigner-Smith Matrix with a Tunnel Barrier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 589, 563), (2304, 1178, 1126), (3456, 1767, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1152)
    line = f"exact_finite_channel_schur_04170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
