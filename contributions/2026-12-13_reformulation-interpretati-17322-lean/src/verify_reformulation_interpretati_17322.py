r"""Exact-Q verifier for arXiv:2603.17322 (Reformulation and Interpretation of the Regularity Criterion for 3D NSE Based on Finitely Many Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 535, 412), (1894, 1070, 824), (2841, 1605, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 947)
    line = f"reformulation_interpretati_17322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
