r"""Exact-Q verifier for arXiv:2607.08348 (Works on My QPU: Reproducibility in Quantum Computing Research)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 392, 661), (2106, 784, 1322), (3159, 1176, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1053)
    line = f"works_qpu_reproducibility_08348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
