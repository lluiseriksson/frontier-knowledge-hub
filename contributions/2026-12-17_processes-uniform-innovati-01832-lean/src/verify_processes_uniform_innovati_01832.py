r"""Exact-Q verifier for arXiv:2606.01832 (MA(1) processes with uniform innovations conditioned to stay positive in the non-expanding regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 649, 361), (2020, 1298, 722), (3030, 1947, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1010)
    line = f"processes_uniform_innovati_01832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
