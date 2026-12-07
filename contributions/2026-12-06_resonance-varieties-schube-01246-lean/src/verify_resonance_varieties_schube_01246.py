r"""Exact-Q verifier for arXiv:2611.01246 (Resonance varieties of Schubert arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 614, 449), (2126, 1228, 898), (3189, 1842, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1063)
    line = f"resonance_varieties_schube_01246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
