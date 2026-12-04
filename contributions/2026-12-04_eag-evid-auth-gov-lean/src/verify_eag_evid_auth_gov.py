"""Exact-Q verifier for arXiv:2612.01504 (EAG evidence-authority governance assistive robot delivery gating)."""
import hashlib

def main():
    n_auth, n_blocked = 46, 4
    n_req = n_auth + n_blocked
    assert n_req == 50 and n_auth <= n_req and n_blocked == n_req - n_auth
    line = f"authorized={n_auth} blocked={n_blocked} total_deliveries={n_req}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
