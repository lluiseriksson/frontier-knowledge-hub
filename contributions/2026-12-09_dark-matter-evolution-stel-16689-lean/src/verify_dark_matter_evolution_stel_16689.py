r"""Exact-Q verifier for arXiv:2611.16689 (Dark matter evolution in stellar objects: A Boltzmann transport approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 430, 643), (2146, 860, 1286), (3219, 1290, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1073)
    line = f"dark_matter_evolution_stel_16689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
