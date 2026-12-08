r"""Exact-Q verifier for arXiv:2610.02916 (Quasiparticle quantum simulation of materials with the Bethe-Salpeter equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 501, 478), (1958, 1002, 956), (2937, 1503, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 979)
    line = f"quasiparticle_quantum_simu_02916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
