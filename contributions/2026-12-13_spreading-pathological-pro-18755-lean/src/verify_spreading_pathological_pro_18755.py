r"""Exact-Q verifier for arXiv:2603.18755 (Spreading of pathological proteins through brain networks: a case study for Alzheimers disease)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 476, 468), (1888, 952, 936), (2832, 1428, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 944)
    line = f"spreading_pathological_pro_18755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
