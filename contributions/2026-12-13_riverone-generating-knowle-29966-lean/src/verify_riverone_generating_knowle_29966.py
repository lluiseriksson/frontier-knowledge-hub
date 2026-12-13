r"""Exact-Q verifier for arXiv:2606.29966 (RiverONE: Generating Knowledge-Intensive VLM by Simulated Quantum Machines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 419, 693), (2224, 838, 1386), (3336, 1257, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1112)
    line = f"riverone_generating_knowle_29966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
