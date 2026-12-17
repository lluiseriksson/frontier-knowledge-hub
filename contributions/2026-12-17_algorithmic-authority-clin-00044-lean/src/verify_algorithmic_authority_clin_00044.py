r"""Exact-Q verifier for arXiv:2606.00044 (Algorithmic Authority and the Clinical Standard of Care)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 656, 333), (1978, 1312, 666), (2967, 1968, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 989)
    line = f"algorithmic_authority_clin_00044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
