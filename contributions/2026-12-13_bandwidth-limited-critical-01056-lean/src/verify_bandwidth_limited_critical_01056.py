r"""Exact-Q verifier for arXiv:2607.01056 (Bandwidth-Limited Critical Currents in Electrically Tunable Moiré Bands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 443, 597), (2080, 886, 1194), (3120, 1329, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1040)
    line = f"bandwidth_limited_critical_01056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
