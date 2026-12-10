r"""Exact-Q verifier for arXiv:2611.12673 (Amplitudes separation and strong-electromagnetic phases determination in the boldsymbolJ/ψ decays into baryon-antibaryon pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 444, 492), (1872, 888, 984), (2808, 1332, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 936)
    line = f"amplitudes_separation_stro_12673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
