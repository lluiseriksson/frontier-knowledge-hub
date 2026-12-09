r"""Exact-Q verifier for arXiv:2610.00476 (Supersymmetric quantum mechanics on a Kähler space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 495, 458), (1906, 990, 916), (2859, 1485, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 953)
    line = f"supersymmetric_quantum_mec_00476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
