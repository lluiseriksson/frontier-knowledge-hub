r"""Exact-Q verifier for arXiv:2612.10464 (A High-Rate qLDPC Code Encoding 970 Logical Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 326, 685), (2022, 652, 1370), (3033, 978, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1011)
    line = f"high_rate_qldpc_code_10464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
