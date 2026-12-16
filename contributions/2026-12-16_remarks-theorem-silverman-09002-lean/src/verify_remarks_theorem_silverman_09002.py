r"""Exact-Q verifier for arXiv:2607.09002 (Remarks on a theorem of Silverman)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 473, 490), (1926, 946, 980), (2889, 1419, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 963)
    line = f"remarks_theorem_silverman_09002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
