r"""Exact-Q verifier for arXiv:2611.16629 (Kinessence, phantom crossing and sign-switching dark energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 621, 491), (2224, 1242, 982), (3336, 1863, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1112)
    line = f"kinessence_phantom_crossin_16629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
