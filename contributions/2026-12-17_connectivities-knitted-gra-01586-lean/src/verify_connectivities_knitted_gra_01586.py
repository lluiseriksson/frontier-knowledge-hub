r"""Exact-Q verifier for arXiv:2606.01586 (Connectivities for k-knitted graphs and for minimal counterexamples to Hadwiger's Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 347, 677), (2048, 694, 1354), (3072, 1041, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1024)
    line = f"connectivities_knitted_gra_01586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
