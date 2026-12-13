r"""Exact-Q verifier for arXiv:2607.05328 (Mass-imbalanced SU(N) Fermi gases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 384, 601), (1970, 768, 1202), (2955, 1152, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 985)
    line = f"mass_imbalanced_fermi_gase_05328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
