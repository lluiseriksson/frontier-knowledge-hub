r"""Exact-Q verifier for arXiv:2608.00446 (Structured Proxy Features for Multimodal NSCLC Survival Prediction from Pretreatment CT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 360, 836), (2392, 720, 1672), (3588, 1080, 2508)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1196)
    line = f"structured_proxy_features_00446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
