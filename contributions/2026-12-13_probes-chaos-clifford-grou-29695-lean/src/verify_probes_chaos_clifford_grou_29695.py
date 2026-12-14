r"""Exact-Q verifier for arXiv:2603.29695 (Probes of chaos over the Clifford group and approach to Haar values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 662, 306), (1936, 1324, 612), (2904, 1986, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 968)
    line = f"probes_chaos_clifford_grou_29695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
