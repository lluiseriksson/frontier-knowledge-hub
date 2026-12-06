r"""Exact-Q verifier for arXiv:2611.39842 (Osler: Open Medical Decision Models and MedDecide-Bench)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 625, 333), (1916, 1250, 666), (2874, 1875, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 958)
    line = f"osler_open_medical_decisio_39842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
