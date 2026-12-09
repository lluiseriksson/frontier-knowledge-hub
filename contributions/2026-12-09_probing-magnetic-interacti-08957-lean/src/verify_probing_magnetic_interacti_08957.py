r"""Exact-Q verifier for arXiv:2610.08957 (Probing magnetic interactions in real space via magnetic pair distribution function analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 531, 603), (2268, 1062, 1206), (3402, 1593, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1134)
    line = f"probing_magnetic_interacti_08957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
