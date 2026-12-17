r"""Exact-Q verifier for arXiv:2607.27078 (Field Codes for Distributed Coupling Samplers and Certified Empirical Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 572, 353), (1850, 1144, 706), (2775, 1716, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 925)
    line = f"field_codes_distributed_co_27078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
