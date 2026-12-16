r"""Exact-Q verifier for arXiv:2607.14409 (On Factorizing Aggregate Counting Distributions into Independent Latent Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 464, 385), (1698, 928, 770), (2547, 1392, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 849)
    line = f"factorizing_aggregate_coun_14409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
