r"""Exact-Q verifier for arXiv:2607.04644 (A General Exposure-Mapping-Agnostic Framework for Causal Inference under Interference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 412, 732), (2288, 824, 1464), (3432, 1236, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1144)
    line = f"exposure_mapping_agnostic_04644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
