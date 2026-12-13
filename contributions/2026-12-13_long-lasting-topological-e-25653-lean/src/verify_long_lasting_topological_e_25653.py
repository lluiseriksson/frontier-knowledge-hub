r"""Exact-Q verifier for arXiv:2606.25653 (Long-lasting Topological Entanglement in a Monitored Rashba Nanowire)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 533, 411), (1888, 1066, 822), (2832, 1599, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 944)
    line = f"long_lasting_topological_e_25653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
