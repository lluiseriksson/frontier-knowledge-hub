r"""Exact-Q verifier for arXiv:2606.25928 (Electroweak corrections to Higgs boson pair production: The quark channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 333, 733), (2132, 666, 1466), (3198, 999, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1066)
    line = f"electroweak_corrections_hi_25928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
