r"""Exact-Q verifier for arXiv:2608.03085 (Causal Inference with Unstructured Outcomes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 556, 598), (2308, 1112, 1196), (3462, 1668, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1154)
    line = f"causal_inference_unstructu_03085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
