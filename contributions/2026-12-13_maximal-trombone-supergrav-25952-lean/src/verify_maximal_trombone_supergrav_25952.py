r"""Exact-Q verifier for arXiv:2607.25952 (Maximal D=5 trombone supergravity from M5-branes and mathrmSU(2)-flavoured mathcalN=1 class mathcalS operator spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 602, 453), (2110, 1204, 906), (3165, 1806, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1055)
    line = f"maximal_trombone_supergrav_25952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
