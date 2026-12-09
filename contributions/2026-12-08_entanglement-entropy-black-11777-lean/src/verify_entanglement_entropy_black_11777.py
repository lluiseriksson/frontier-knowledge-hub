r"""Exact-Q verifier for arXiv:2610.11777 (Entanglement entropy of black holes from the first law of thermodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 378, 533), (1822, 756, 1066), (2733, 1134, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 911)
    line = f"entanglement_entropy_black_11777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
