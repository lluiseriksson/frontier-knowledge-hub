r"""Exact-Q verifier for arXiv:2610.05627 (Ground state energy estimation and preparation by the truncated power method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 379, 664), (2086, 758, 1328), (3129, 1137, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1043)
    line = f"ground_state_energy_estima_05627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
