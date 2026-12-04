"""Exact-Q verifier for arXiv:2612.03221 (AutoModelX asynchronous exploration + staged verification overlap)."""
import hashlib

def main():
    t_exp, t_ver = 18, 45
    t_sync = t_exp + t_ver
    t_async = max(t_exp, t_ver)
    assert t_async == 45 <= 63 == t_sync and t_sync - t_async == min(t_exp, t_ver) == 18
    line = f"sync={t_sync} async={t_async} overlap_saved={t_sync - t_async}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
