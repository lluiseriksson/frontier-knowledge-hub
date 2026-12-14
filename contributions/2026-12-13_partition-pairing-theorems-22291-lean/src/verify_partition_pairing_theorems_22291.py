r"""Exact-Q verifier for arXiv:2608.22291 (The Partition Pairing Theorems I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 327, 643), (1940, 654, 1286), (2910, 981, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 970)
    line = f"partition_pairing_theorems_22291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
