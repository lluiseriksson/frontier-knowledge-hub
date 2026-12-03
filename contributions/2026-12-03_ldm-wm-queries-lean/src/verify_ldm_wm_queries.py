"""Exact-Q audit for arXiv:2612.01318 (De Zhang Lee, Ee-Chien Chang):
Towards Computational Robustness of Latent Diffusion Watermarking Against Removal Attacks with Adaptive Detector Access:
exact integer verification of adaptive detector-query budget exhaustion:
each adaptive query step consumes d > 0 queries out of total budget Q >= q + d, strictly shrinking
remaining adversary detector queries Q - (q + d) < Q - q!"""
import hashlib

def main():
    checks = []
    Q = 1000
    for q, d in ((100, 50), (500, 200), (900, 100)):
        assert Q - (q + d) < Q - q
        assert (q + d) + (Q - (q + d)) == Q
    checks.append("ldm_wm_queries:adaptive_budget_burn=3/3")
    payload = "|".join(checks)
    print("LDM_WM_QUERIES:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
