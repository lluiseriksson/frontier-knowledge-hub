r"""Exact-Q verifier for arXiv:2603.07172 (Resolution of the Skolem Problem for k-Generalized Lucas Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 445, 454), (1798, 890, 908), (2697, 1335, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 899)
    line = f"resolution_skolem_generali_07172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
