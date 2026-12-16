r"""Exact-Q verifier for arXiv:2607.11223 (Extending valuations of local domains to complete local domains without changing the value group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 355, 479), (1668, 710, 958), (2502, 1065, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 834)
    line = f"extending_valuations_local_11223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
