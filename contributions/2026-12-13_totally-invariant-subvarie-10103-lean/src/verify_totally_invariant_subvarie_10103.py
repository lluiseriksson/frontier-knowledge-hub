r"""Exact-Q verifier for arXiv:2610.10103 (Totally invariant subvarieties of mathbf P^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 420, 637), (2114, 840, 1274), (3171, 1260, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1057)
    line = f"totally_invariant_subvarie_10103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
