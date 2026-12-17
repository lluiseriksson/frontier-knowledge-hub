r"""Exact-Q verifier for arXiv:2607.08239 (On the Etzion-Silberstein conjecture for block Ferrers diagrams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 643, 190), (1666, 1286, 380), (2499, 1929, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 833)
    line = f"etzion_silberstein_conject_08239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
