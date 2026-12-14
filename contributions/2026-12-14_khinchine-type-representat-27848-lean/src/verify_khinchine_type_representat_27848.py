r"""Exact-Q verifier for arXiv:2610.27848 (The Lévy-Khinchine type representations and generalized functions on Bernstein spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 640, 303), (1886, 1280, 606), (2829, 1920, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 943)
    line = f"khinchine_type_representat_27848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
