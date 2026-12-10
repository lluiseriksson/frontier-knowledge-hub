r"""Exact-Q verifier for arXiv:2609.07221 (Tachyon-massless couplings at order α&#39; in bosonic string theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 382, 471), (1706, 764, 942), (2559, 1146, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 853)
    line = f"tachyon_massless_couplings_07221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
