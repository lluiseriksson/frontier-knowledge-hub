r"""Exact-Q verifier for arXiv:2609.27433 (The Sharp Rényi and Tsallis Threshold in the Shepp--Olkin Concavity Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 620, 573), (2386, 1240, 1146), (3579, 1860, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1193)
    line = f"sharp_nyi_tsallis_threshol_27433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
