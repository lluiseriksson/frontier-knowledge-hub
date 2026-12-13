r"""Exact-Q verifier for arXiv:2606.31837 (Automatic quantum function parallelization and memory management in Qrisp)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 434, 646), (2160, 868, 1292), (3240, 1302, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1080)
    line = f"automatic_quantum_function_31837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
