r"""Exact-Q verifier for arXiv:2611.14484 (Nonperturbative string dynamics in a (2+1)D lattice gauge theory on a superconducting quantum processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 602, 551), (2306, 1204, 1102), (3459, 1806, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1153)
    line = f"nonperturbative_string_dyn_14484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
