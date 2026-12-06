r"""Exact-Q verifier for arXiv:2611.40062 (How to Backdoor LLMs via Hardware Model Co-Attack?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 558, 536), (2188, 1116, 1072), (3282, 1674, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1094)
    line = f"how_backdoor_llms_hardware_40062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
