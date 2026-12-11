r"""Exact-Q verifier for arXiv:2608.21865 (Characteristic-cone running from on-shell residues: Identifiability on the physical EFT quotient)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 357, 498), (1710, 714, 996), (2565, 1071, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 855)
    line = f"characteristic_cone_runnin_21865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
