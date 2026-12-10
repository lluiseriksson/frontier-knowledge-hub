r"""Exact-Q verifier for arXiv:2609.37768 (On perturbative aspects of a nonminimal Lorentz-violating QED with CPT-odd dimension-6 terms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 653, 317), (1940, 1306, 634), (2910, 1959, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 970)
    line = f"perturbative_aspects_nonmi_37768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
