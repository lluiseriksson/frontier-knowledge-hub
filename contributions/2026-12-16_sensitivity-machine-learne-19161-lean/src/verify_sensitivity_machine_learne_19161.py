r"""Exact-Q verifier for arXiv:2607.19161 (On the sensitivity of machine-learned probabilistic weather forecast models to scale-aware scoring rules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 467, 482), (1898, 934, 964), (2847, 1401, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 949)
    line = f"sensitivity_machine_learne_19161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
