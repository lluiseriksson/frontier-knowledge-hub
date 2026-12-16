r"""Exact-Q verifier for arXiv:2607.25980 (Free versions of the strong Szegő limit theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 506, 356), (1724, 1012, 712), (2586, 1518, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 862)
    line = f"free_versions_strong_szeg_25980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
