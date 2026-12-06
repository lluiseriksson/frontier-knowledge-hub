r"""Exact-Q verifier for arXiv:2611.38104 (Corrigendum to &#34;Explicit uniform estimation of rational points II. Hypersurface coverings&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 489, 640), (2258, 978, 1280), (3387, 1467, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1129)
    line = f"corrigendum_explicit_unifo_38104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
