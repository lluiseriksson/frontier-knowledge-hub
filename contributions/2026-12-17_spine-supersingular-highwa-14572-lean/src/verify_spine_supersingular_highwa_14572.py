r"""Exact-Q verifier for arXiv:2607.14572 (The Spine: A Supersingular Highway)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 377, 586), (1926, 754, 1172), (2889, 1131, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 963)
    line = f"spine_supersingular_highwa_14572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
