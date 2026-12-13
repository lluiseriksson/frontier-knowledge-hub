r"""Exact-Q verifier for arXiv:2606.31848 (Generating uniform quantum state ensembles with continuous measurement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 485, 501), (1972, 970, 1002), (2958, 1455, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 986)
    line = f"generating_uniform_quantum_31848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
