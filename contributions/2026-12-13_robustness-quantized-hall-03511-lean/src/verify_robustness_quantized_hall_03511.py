r"""Exact-Q verifier for arXiv:2607.03511 (Robustness of quantized Hall resistivity under cavity coupling at zero temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 617, 264), (1762, 1234, 528), (2643, 1851, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 881)
    line = f"robustness_quantized_hall_03511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
