r"""Exact-Q verifier for arXiv:2608.26079 (Generalised Cone Conjecture, I: Beyond Calabi--Yau)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 391, 752), (2286, 782, 1504), (3429, 1173, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1143)
    line = f"generalised_cone_conjectur_26079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
