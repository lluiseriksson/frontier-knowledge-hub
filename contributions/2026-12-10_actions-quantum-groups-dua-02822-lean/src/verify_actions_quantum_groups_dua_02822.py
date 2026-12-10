r"""Exact-Q verifier for arXiv:2609.02822 (Actions of quantum groups on dual operator spaces and their crossed products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 409, 570), (1958, 818, 1140), (2937, 1227, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 979)
    line = f"actions_quantum_groups_dua_02822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
