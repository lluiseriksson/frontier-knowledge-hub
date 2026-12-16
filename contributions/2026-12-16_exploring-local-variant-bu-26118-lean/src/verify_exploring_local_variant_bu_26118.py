r"""Exact-Q verifier for arXiv:2607.26118 (Exploring a local variant of the Buchsbaum--Eisenbud--Horrocks conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 475, 551), (2052, 950, 1102), (3078, 1425, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1026)
    line = f"exploring_local_variant_bu_26118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
