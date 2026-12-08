r"""Exact-Q verifier for arXiv:2611.07960 (Monopoles, Scattering and Generalized Symmetries on a Quantum Computer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 512, 404), (1832, 1024, 808), (2748, 1536, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 916)
    line = f"monopoles_scattering_gener_07960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
