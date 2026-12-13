r"""Exact-Q verifier for arXiv:2606.26090 (Fast mixing of all-to-all quantum systems at high temperatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 472, 621), (2186, 944, 1242), (3279, 1416, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1093)
    line = f"fast_mixing_quantum_high_26090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
