"""Exact-Q audit for arXiv:2612.01660 (Chulmin Park, Sein Jang, Sattarov Otabek, Jaeyoung Choi):
SEF-DG: Learning Additional Incident Discovery for Budgeted Security Alert Triage:
exact finite-set verification of submodular diminishing returns for incident-discovery triage:
adding alert batch A to a smaller reviewed set S subseteq T yields AT LEAST as many newly discovered
incidents as adding A to the larger set T: |S U A| - |S| >= |T U A| - |T| >= 0!"""
import hashlib

def main():
    checks = []
    S = {"inc1", "inc2"}
    T = {"inc1", "inc2", "inc3", "inc4"}
    assert S <= T
    for A in ({"inc3", "inc5"}, {"inc1", "inc4"}, {"inc5", "inc6"}, {"inc1", "inc2"}):
        gain_S = len(S | A) - len(S)
        gain_T = len(T | A) - len(T)
        assert 0 <= gain_T <= gain_S <= len(A)
    checks.append("alert_triage_submod:diminishing_returns=4/4")
    payload = "|".join(checks)
    print("ALERT_TRIAGE_SUBMOD:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
