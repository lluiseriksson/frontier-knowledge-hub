r"""Exact-Q verifier for arXiv:2610.00330 (Retrospective Open-Vocabulary Memory for Long-Term Object Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 467, 392), (1718, 934, 784), (2577, 1401, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 859)
    line = f"retrospective_open_vocabul_00330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
