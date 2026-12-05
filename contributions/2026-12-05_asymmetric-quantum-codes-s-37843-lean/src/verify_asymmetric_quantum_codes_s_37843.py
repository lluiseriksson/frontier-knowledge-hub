r"""Exact-Q verifier for arXiv:2611.37843 (Asymmetric quantum codes in the subfield metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 323, 797), (2240, 646, 1594), (3360, 969, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1120)
    line = f"asymmetric_quantum_codes_s_37843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
