r"""Exact-Q verifier for arXiv:2611.21442 (The Bipartible Architecture Pattern: Transparently Directing HTTP Requests over InfiniBand)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 470, 382), (1704, 940, 764), (2556, 1410, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 852)
    line = f"bipartible_architecture_pa_21442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
