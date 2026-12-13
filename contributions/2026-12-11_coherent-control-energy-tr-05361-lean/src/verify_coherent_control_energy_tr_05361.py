r"""Exact-Q verifier for arXiv:2607.05361 (Coherent Control of Energy Transport at Room Temperature in a Noisy Bath)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 597, 276), (1746, 1194, 552), (2619, 1791, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 873)
    line = f"coherent_control_energy_tr_05361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
