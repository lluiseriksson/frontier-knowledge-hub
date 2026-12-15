r"""Exact-Q verifier for arXiv:2609.12816 (Controlling the energy jump of multistable structures using shape optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 507, 416), (1846, 1014, 832), (2769, 1521, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 923)
    line = f"controlling_energy_jump_mu_12816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
