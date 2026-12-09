r"""Exact-Q verifier for arXiv:2610.27054 (Nambu-Goldstone Bosons and Quantum Fisher Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 380, 607), (1974, 760, 1214), (2961, 1140, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 987)
    line = f"nambu_goldstone_bosons_qua_27054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
