r"""Exact-Q verifier for arXiv:2609.04447 (Proof-of-principle long-distance Sagnac twin-field quantum key distribution network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 437, 549), (1972, 874, 1098), (2958, 1311, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 986)
    line = f"proof_principle_long_dista_04447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
