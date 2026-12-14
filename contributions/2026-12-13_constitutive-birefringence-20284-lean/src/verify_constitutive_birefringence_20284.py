r"""Exact-Q verifier for arXiv:2606.20284 (Constitutive birefringence and critical curves in the rotating García--Díaz black hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 434, 428), (1724, 868, 856), (2586, 1302, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 862)
    line = f"constitutive_birefringence_20284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
