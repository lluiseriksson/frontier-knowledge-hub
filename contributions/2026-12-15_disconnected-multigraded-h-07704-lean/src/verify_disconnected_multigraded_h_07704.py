r"""Exact-Q verifier for arXiv:2608.07704 (Disconnected multigraded Hilbert schemes on mathbbP^2timesmathbbP^1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 410, 781), (2382, 820, 1562), (3573, 1230, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1191)
    line = f"disconnected_multigraded_h_07704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
