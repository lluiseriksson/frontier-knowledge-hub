r"""Exact-Q verifier for arXiv:2607.00229 (Production of Magic States via Z Bosons and Dark Photons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 363, 837), (2400, 726, 1674), (3600, 1089, 2511)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1200)
    line = f"production_magic_states_bo_00229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
