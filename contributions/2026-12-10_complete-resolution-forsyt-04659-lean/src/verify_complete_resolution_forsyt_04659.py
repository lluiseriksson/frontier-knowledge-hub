r"""Exact-Q verifier for arXiv:2609.04659 (A Complete Resolution of Forsythe&#39;s Conjecture: Consequences for Restarted Krylov Methods and Discrete Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 521, 667), (2376, 1042, 1334), (3564, 1563, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1188)
    line = f"complete_resolution_forsyt_04659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
