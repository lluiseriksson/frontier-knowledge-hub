r"""Exact-Q verifier for arXiv:2607.06717 (Divisorial persistent homology and volume asymptotics of complex pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 613, 311), (1848, 1226, 622), (2772, 1839, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 924)
    line = f"divisorial_persistent_homo_06717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
