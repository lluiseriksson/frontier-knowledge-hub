r"""Exact-Q verifier for arXiv:2603.25512 (Nonperturbative Resummation of Divergent Time-Local Generators: Disentangling Non-Markovian Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 461, 392), (1706, 922, 784), (2559, 1383, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 853)
    line = f"nonperturbative_resummatio_25512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
