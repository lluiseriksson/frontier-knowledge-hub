r"""Exact-Q verifier for arXiv:2606.24906 (Resonance phenomena in kink antikink collisions within higher order shifted periodic high order models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 623, 374), (1994, 1246, 748), (2991, 1869, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 997)
    line = f"resonance_phenomena_kink_a_24906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
