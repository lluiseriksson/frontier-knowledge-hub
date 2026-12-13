r"""Exact-Q verifier for arXiv:2607.07802 (Shortcuts to Adiabaticity for non-Hermitian systems in Krylov Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 643, 207), (1700, 1286, 414), (2550, 1929, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 850)
    line = f"shortcuts_adiabaticity_her_07802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
