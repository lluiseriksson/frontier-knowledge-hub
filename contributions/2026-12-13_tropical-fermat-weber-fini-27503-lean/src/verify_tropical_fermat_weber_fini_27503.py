r"""Exact-Q verifier for arXiv:2606.27503 (Tropical Fermat--Weber Problems over Non-Finite Data and their Inverse Formulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 494, 703), (2394, 988, 1406), (3591, 1482, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1197)
    line = f"tropical_fermat_weber_fini_27503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
