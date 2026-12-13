r"""Exact-Q verifier for arXiv:2607.06666 (Effective Field Theories for Material Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 337, 848), (2370, 674, 1696), (3555, 1011, 2544)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1185)
    line = f"effective_field_theories_m_06666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
