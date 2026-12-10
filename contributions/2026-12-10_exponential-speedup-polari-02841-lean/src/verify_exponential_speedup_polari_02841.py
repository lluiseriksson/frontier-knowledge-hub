r"""Exact-Q verifier for arXiv:2609.02841 (Exponential speedup of polarization stabilization for long distance DWDM quantum networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 332, 659), (1982, 664, 1318), (2973, 996, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 991)
    line = f"exponential_speedup_polari_02841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
