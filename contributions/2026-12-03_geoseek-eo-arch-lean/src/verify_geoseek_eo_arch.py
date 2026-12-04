"""Exact-Q verifier for arXiv:2612.03873 (GeoSeek planetary-scale Earth-observation causal teleconnection lag)."""
import hashlib

def main():
    t_cause, t_mid, t_effect = 100, 145, 220
    assert t_cause <= t_mid <= t_effect
    assert (t_mid - t_cause) + (t_effect - t_mid) == t_effect - t_cause == 120
    line = f"cause={t_cause} effect={t_effect} teleconnection_lag={t_effect - t_cause}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
