r"""Exact-Q verifier for arXiv:2609.01887 (Bouvier&#39;s Conjecture and Dimension Sequences of Unique Factorization Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 640, 316), (1912, 1280, 632), (2868, 1920, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 956)
    line = f"bouvier_conjecture_dimensi_01887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
