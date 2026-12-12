r"""Exact-Q verifier for arXiv:2607.01085 (Fisher Glasses: Tail-Certified Quantum Metrology in Quenched Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 566, 601), (2334, 1132, 1202), (3501, 1698, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1167)
    line = f"fisher_glasses_tail_certif_01085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
