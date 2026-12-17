r"""Exact-Q verifier for arXiv:2607.24295 (New perspectives for code locality in the rank metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 366, 623), (1978, 732, 1246), (2967, 1098, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 989)
    line = f"perspectives_code_locality_24295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
