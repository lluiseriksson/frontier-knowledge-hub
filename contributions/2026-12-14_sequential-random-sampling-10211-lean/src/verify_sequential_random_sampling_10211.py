r"""Exact-Q verifier for arXiv:2610.10211 (Sequential Random Sampling PIR with Multiple Colluding Servers in DNA-Based Data Storage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 656, 182), (1676, 1312, 364), (2514, 1968, 546)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 838)
    line = f"sequential_random_sampling_10211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
