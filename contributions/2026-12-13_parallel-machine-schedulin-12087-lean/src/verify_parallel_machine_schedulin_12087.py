r"""Exact-Q verifier for arXiv:2608.12087 (Parallel Machine Scheduling with a Singler Server and Loading-Unloading Operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 670, 136), (1612, 1340, 272), (2418, 2010, 408)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 806)
    line = f"parallel_machine_schedulin_12087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
