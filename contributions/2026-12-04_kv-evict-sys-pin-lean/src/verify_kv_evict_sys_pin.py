"""Exact-Q verifier for arXiv:2612.00909 (KV-cache eviction shared system-prompt pinning amortization)."""
import hashlib

def main():
    l_sys, n_agents, l_user = 256, 8, 128
    kv_shared = l_sys + n_agents * l_user
    kv_dup = n_agents * (l_sys + l_user)
    assert kv_shared == 1280 < 3072 == kv_dup
    line = f"pinned_shared_kv={kv_shared} dup_sys_kv={kv_dup}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
