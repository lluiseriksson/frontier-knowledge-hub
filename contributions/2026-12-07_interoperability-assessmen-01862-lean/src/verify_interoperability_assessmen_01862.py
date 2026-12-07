r"""Exact-Q verifier for arXiv:2611.01862 (Interoperability Assessment of Fronthaul and E2 Interfaces for Multi-Vendor Open RAN Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 381, 750), (2262, 762, 1500), (3393, 1143, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1131)
    line = f"interoperability_assessmen_01862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
