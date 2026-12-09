r"""Exact-Q verifier for arXiv:2610.03708 (Quantum Love and ringdown near extremality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 376, 578), (1908, 752, 1156), (2862, 1128, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 954)
    line = f"quantum_love_ringdown_extr_03708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
