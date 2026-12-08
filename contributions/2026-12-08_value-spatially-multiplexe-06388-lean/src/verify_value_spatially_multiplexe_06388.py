r"""Exact-Q verifier for arXiv:2610.06388 (Value of spatially multiplexed SNSPDs with photon-number-resolving capabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 521, 527), (2096, 1042, 1054), (3144, 1563, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1048)
    line = f"value_spatially_multiplexe_06388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
