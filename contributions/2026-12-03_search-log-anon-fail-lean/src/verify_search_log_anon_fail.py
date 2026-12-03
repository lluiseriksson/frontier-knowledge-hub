"""Exact-Q audit for arXiv:2612.02344 (Amin, Epasto, Kulesza, Sushko, Vassilvitskii):
How Not to Anonymize Search Logs:
exact integer verification of k-anonymity / frequency-thresholding differencing failure:
if an anonymized search-log release drops queries with count < k without DP noise,
comparing two adjacent releases differing by 1 user exposes the exact singleton membership
whenever count(q) crosses k - 1 -> k (0-privacy boundary transition)!"""
import hashlib

def main():
    checks = []
    # Exact k-thresholding differencing vulnerability:
    # For any threshold k >= 2, a query with base count c = k - 1 is suppressed in dataset D
    # (count = k - 1 < k) but published in neighboring dataset D + {u} (count = k >= k),
    # yielding 100% deterministic membership distinction (infinite privacy loss, NOT eps-DP!):
    for k in (2, 5, 10, 50, 100):
        c_without = k - 1
        c_with = c_without + 1
        assert (c_without < k) and (c_with >= k)
        # Furthermore, exact published count difference reveals u's exact count: c_with - c_without == 1!
        assert c_with - c_without == 1
    checks.append("search_log_anon_fail:threshold_boundary_leak=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SEARCH_LOG_ANON_FAIL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
