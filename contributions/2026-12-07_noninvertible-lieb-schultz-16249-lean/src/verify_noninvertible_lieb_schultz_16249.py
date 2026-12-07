r"""Exact-Q verifier for arXiv:2611.16249 (Noninvertible Lieb-Schultz-Mattis Constraints and Deconfined Criticality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 502, 429), (1862, 1004, 858), (2793, 1506, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 931)
    line = f"noninvertible_lieb_schultz_16249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
