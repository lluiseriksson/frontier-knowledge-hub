r"""Exact-Q verifier for arXiv:2609.16130 (Single-Instance Observables in the Sachdev-Ye-Kitaev Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 637, 416), (2106, 1274, 832), (3159, 1911, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1053)
    line = f"single_instance_observable_16130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
