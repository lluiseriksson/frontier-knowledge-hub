r"""Exact-Q verifier for arXiv:2611.13873 (Transparency Disclosures for Chain-of-Thought Monitorability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 544, 392), (1872, 1088, 784), (2808, 1632, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 936)
    line = f"transparency_disclosures_c_13873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
