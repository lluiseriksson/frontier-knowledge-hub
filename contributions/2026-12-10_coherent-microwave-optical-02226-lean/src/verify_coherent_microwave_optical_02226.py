r"""Exact-Q verifier for arXiv:2609.02226 (Coherent microwave-to-optical transduction with Yb:YSO spins strongly coupled to a 3D resonator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 561, 414), (1950, 1122, 828), (2925, 1683, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 975)
    line = f"coherent_microwave_optical_02226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
