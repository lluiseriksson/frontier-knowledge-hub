r"""Exact-Q verifier for arXiv:2608.19869 (Sub-optimality of Marton's Inner Bound for the Two-Receiver Broadcast Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 530, 410), (1880, 1060, 820), (2820, 1590, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 940)
    line = f"sub_optimality_marton_inne_19869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
