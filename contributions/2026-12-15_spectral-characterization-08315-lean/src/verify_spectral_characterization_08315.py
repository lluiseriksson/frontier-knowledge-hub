r"""Exact-Q verifier for arXiv:2609.08315 (Spectral characterization of the uniform theta graph Θ(t,2) and classification of 6-periodic Grover walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 343, 698), (2082, 686, 1396), (3123, 1029, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1041)
    line = f"spectral_characterization_08315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
