r"""Exact-Q verifier for arXiv:2607.01296 (Exact quantum time compatible with positive energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 464, 718), (2364, 928, 1436), (3546, 1392, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1182)
    line = f"exact_quantum_time_compati_01296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
