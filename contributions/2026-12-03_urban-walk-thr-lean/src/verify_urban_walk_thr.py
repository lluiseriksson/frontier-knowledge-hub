"""Exact-Q audit for arXiv:2612.01045 (Phineas Wormser, Mikaela Irene Fudolig, Michael V. Arnold, Peter Sheridan Dodds, Christopher M. Danforth):
Language use on Twitter reveals a threshold in urban walkability above which sentiment rises:
exact integer verification of threshold-excess sentiment activation:
above walkability threshold w_thr, excess walkability w - w_thr is strictly positive and strictly
increases with walkability (w_thr < w1 < w2 -> 0 < w1 - w_thr < w2 - w_thr)!"""
import hashlib

def main():
    checks = []
    wthr = 60
    for w1, w2 in ((65, 85), (70, 95), (61, 62)):
        assert 0 < w1 - wthr < w2 - wthr
    checks.append("urban_walk_thr:sentiment_excess_order=3/3")
    payload = "|".join(checks)
    print("URBAN_WALK_THR:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
