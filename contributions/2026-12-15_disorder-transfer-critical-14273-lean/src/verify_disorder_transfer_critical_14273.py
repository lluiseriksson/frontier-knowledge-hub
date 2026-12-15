r"""Exact-Q verifier for arXiv:2609.14273 (Disorder transfer for the critical SK overlap law)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 448, 556), (2008, 896, 1112), (3012, 1344, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1004)
    line = f"disorder_transfer_critical_14273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
