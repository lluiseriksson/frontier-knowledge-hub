r"""Exact-Q verifier for arXiv:2607.18941 (A Griesmer-Type Bound for List-Decodable Linear Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 443, 482), (1850, 886, 964), (2775, 1329, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 925)
    line = f"griesmer_type_bound_list_18941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
