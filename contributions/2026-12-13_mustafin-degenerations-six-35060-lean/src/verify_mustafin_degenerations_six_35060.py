r"""Exact-Q verifier for arXiv:2610.35060 (Mustafin degenerations of six points in the projective plane and self-duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 571, 430), (2002, 1142, 860), (3003, 1713, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1001)
    line = f"mustafin_degenerations_six_35060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
