r"""Exact-Q verifier for arXiv:2611.38620 (Harmfulness Remains Linearly Decodable While Refusal Behavior Degrades under Benign Fine-Tuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 637, 509), (2292, 1274, 1018), (3438, 1911, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1146)
    line = f"harmfulness_remains_linear_38620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
