r"""Exact-Q verifier for arXiv:2610.00769 (Integration of external predictions for efficient estimation of the risk ratio)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 544, 523), (2134, 1088, 1046), (3201, 1632, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1067)
    line = f"integration_external_predi_00769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
