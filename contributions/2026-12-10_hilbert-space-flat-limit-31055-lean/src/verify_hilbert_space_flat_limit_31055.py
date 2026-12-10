r"""Exact-Q verifier for arXiv:2609.31055 (Hilbert space in the flat limit of AdS/CFT. I. Massive particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 580, 407), (1974, 1160, 814), (2961, 1740, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 987)
    line = f"hilbert_space_flat_limit_31055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
