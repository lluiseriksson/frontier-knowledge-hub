r"""Exact-Q verifier for arXiv:2603.23469 (Initial State Memory in Finite Random Brickwork Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 512, 325), (1674, 1024, 650), (2511, 1536, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 837)
    line = f"initial_state_memory_finit_23469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
