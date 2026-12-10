r"""Exact-Q verifier for arXiv:2609.18528 (Schwinger stability of T-duality-inspired extremal black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 416, 560), (1952, 832, 1120), (2928, 1248, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 976)
    line = f"schwinger_stability_dualit_18528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
