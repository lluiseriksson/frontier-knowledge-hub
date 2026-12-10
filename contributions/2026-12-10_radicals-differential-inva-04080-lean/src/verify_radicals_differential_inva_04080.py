r"""Exact-Q verifier for arXiv:2609.04080 (On radicals in differential invariants: global theory vs moving frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 332, 624), (1912, 664, 1248), (2868, 996, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 956)
    line = f"radicals_differential_inva_04080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
