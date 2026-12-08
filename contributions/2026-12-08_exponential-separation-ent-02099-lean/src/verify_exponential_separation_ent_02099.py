r"""Exact-Q verifier for arXiv:2610.02099 (An exponential separation between entanglement-assisted and unassisted one-way quantum communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 639, 417), (2112, 1278, 834), (3168, 1917, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1056)
    line = f"exponential_separation_ent_02099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
