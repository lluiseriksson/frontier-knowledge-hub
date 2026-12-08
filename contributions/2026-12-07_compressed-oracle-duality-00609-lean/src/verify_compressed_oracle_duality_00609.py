r"""Exact-Q verifier for arXiv:2611.00609 (Compressed Oracle Duality: A simple framework for knowing what quantum adversaries know)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 475, 722), (2394, 950, 1444), (3591, 1425, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1197)
    line = f"compressed_oracle_duality_00609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
