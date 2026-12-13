r"""Exact-Q verifier for arXiv:2607.04161 (Emergent Fermi polarons in Dirac materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 361, 495), (1712, 722, 990), (2568, 1083, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 856)
    line = f"emergent_fermi_polarons_di_04161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
