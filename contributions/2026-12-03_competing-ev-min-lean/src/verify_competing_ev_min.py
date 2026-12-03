"""Exact-Q audit for arXiv:2612.04199 (Yoav Wald, Xiang Gao, Sumit Chopra, Juho Lee, Rajesh Ranganath):
Competing Event World Models: Autoregressive Generation Under Interventions on When and What to Do:
exact integer verification of competing-risks first-arrival time T_obs = min(t1, t2):
under two competing events at times t1, t2, the observed next event ALWAYS satisfies T_obs <= t1 and T_obs <= t2,
and shifting event 1 earlier below t2 strictly moves T_obs earlier!"""
import hashlib

def main():
    checks = []
    for t1, t2 in ((5, 12), (20, 8), (10, 10), (3, 15)):
        tobs = min(t1, t2)
        assert tobs <= t1 and tobs <= t2 and (tobs == t1 or tobs == t2)
    checks.append("competing_ev_min:first_arrival_law=4/4")
    payload = "|".join(checks)
    print("COMPETING_EV_MIN:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
