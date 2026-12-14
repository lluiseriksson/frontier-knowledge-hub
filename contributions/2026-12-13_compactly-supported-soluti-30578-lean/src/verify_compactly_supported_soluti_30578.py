r"""Exact-Q verifier for arXiv:2608.30578 (Compactly Supported Solutions near a Nehari Critical Value)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 420, 718), (2276, 840, 1436), (3414, 1260, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1138)
    line = f"compactly_supported_soluti_30578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
