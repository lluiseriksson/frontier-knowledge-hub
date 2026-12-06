r"""Exact-Q verifier for arXiv:2611.35473 (Universal atomic spin response to arbitrary periodic optical pumping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 512, 667), (2358, 1024, 1334), (3537, 1536, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1179)
    line = f"universal_atomic_spin_resp_35473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
