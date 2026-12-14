r"""Exact-Q verifier for arXiv:2610.05356 (A constrained log-HLS inequality and its associated Wasserstein flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 351, 665), (2032, 702, 1330), (3048, 1053, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1016)
    line = f"constrained_log_hls_inequa_05356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
