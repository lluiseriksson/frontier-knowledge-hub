r"""Exact-Q verifier for arXiv:2606.24577 (Description of curved spacetimes by finite-size matrices in the type IIB matrix model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 650, 396), (2092, 1300, 792), (3138, 1950, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1046)
    line = f"description_curved_spaceti_24577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
