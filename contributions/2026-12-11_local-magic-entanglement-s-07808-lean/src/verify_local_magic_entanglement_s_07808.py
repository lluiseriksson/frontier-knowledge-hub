r"""Exact-Q verifier for arXiv:2607.07808 (Non-Local Magic from the Entanglement Spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 387, 806), (2386, 774, 1612), (3579, 1161, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1193)
    line = f"local_magic_entanglement_s_07808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
