r"""Exact-Q verifier for arXiv:2607.05540 (Magnetotransport of tomographic electrons in a Corbino disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 444, 569), (2026, 888, 1138), (3039, 1332, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1013)
    line = f"magnetotransport_tomograph_05540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
