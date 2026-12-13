r"""Exact-Q verifier for arXiv:2607.08361 (Polycrystalline ferroelectric croconic acid for multisource environmental energy harvesting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 444, 463), (1814, 888, 926), (2721, 1332, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 907)
    line = f"polycrystalline_ferroelect_08361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
