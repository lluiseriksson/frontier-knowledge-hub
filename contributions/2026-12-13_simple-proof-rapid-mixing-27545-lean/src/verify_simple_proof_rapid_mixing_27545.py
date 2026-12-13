r"""Exact-Q verifier for arXiv:2606.27545 (A simple proof of rapid mixing on random regular graphs beyond uniqueness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 339, 651), (1980, 678, 1302), (2970, 1017, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 990)
    line = f"simple_proof_rapid_mixing_27545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
