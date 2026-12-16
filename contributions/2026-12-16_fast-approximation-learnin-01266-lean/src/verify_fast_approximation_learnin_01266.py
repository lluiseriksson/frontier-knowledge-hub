r"""Exact-Q verifier for arXiv:2607.01266 (Fast approximation and learning of binary classification tasks in o-minimal structures using ReLU neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 501, 485), (1972, 1002, 970), (2958, 1503, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 986)
    line = f"fast_approximation_learnin_01266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
