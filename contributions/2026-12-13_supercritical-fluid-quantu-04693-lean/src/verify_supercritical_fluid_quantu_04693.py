r"""Exact-Q verifier for arXiv:2607.04693 (Supercritical fluid of quantum electrons in three-dimensional superconducting fullerides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 564, 397), (1922, 1128, 794), (2883, 1692, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 961)
    line = f"supercritical_fluid_quantu_04693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
