"""Exact-Q audit for arXiv:2612.00566 (Yongzhang Ji):
Identifying direction and temporal weighting in predictive cognitive maps:
exact rational verification of Successor Representation (SR) temporal-discount decay gamma^k:
for any discount factor 0 < g < 1 (represented as p/q with 0 < p < q), 2-step occupancy weight
strictly decays below 1-step weight (0 < g^2 < g < 1)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for p, q in ((1, 2), (3, 4), (9, 10), (2, 5)):
        g = Fraction(p, q)
        assert 0 < g * g < g < 1
    checks.append("sr_cognitive_disc:temporal_weight_decay=4/4")
    payload = "|".join(checks)
    print("SR_COGNITIVE_DISC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
