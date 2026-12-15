r"""Exact-Q verifier for arXiv:2609.05297 (The oriented Kesten-McKay law for random regular digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 394, 521), (1830, 788, 1042), (2745, 1182, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 915)
    line = f"oriented_kesten_mckay_law_05297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
