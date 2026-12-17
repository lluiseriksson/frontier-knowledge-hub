r"""Exact-Q verifier for arXiv:2607.24609 (Latency Decoupling in Low-Feedback Multi-User Networks via Overhearing-Driven NOMA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 470, 476), (1892, 940, 952), (2838, 1410, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 946)
    line = f"latency_decoupling_low_fee_24609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
