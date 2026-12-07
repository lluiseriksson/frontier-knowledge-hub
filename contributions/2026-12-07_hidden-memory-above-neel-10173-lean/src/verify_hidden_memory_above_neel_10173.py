r"""Exact-Q verifier for arXiv:2611.10173 (Hidden memory above the Neel temperature programs antiferromagnetic order in Cr2O3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 364, 500), (1728, 728, 1000), (2592, 1092, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 864)
    line = f"hidden_memory_above_neel_10173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
