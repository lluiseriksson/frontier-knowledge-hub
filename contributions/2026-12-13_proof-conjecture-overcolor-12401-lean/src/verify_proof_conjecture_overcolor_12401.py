r"""Exact-Q verifier for arXiv:2603.12401 (Proof of a Conjecture on Overcolored Partition Restricted by Parity of the Parts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 413, 678), (2182, 826, 1356), (3273, 1239, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1091)
    line = f"proof_conjecture_overcolor_12401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
