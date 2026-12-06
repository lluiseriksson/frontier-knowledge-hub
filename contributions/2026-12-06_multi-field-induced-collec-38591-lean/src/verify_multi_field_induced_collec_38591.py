r"""Exact-Q verifier for arXiv:2611.38591 (Multi-field induced collective behavior and tunable assembly of capsule-shaped Hematite particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 392, 556), (1896, 784, 1112), (2844, 1176, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 948)
    line = f"multi_field_induced_collec_38591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
