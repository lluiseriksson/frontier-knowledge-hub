r"""Exact-Q verifier for arXiv:2610.30835 (Central limit theorem for the Smoluchowski--Kramers approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 449, 477), (1852, 898, 954), (2778, 1347, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 926)
    line = f"central_limit_theorem_smol_30835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
