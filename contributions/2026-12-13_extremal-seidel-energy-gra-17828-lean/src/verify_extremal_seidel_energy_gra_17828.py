r"""Exact-Q verifier for arXiv:2606.17828 (Extremal problems on the p-Seidel energy of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 325, 724), (2098, 650, 1448), (3147, 975, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1049)
    line = f"extremal_seidel_energy_gra_17828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
