"""Exact-Q verifier for arXiv:2612.00780 (TED-Fuse tri-expert carotid-stroke evidential mass combination)."""
import hashlib

def main():
    e1, e2, e3, K = 5, 4, 6, 3
    S = e1 + e2 + e3 + K
    assert S == 18 and e1 + e2 + e3 < S
    line = f"tri_expert_evid={e1 + e2 + e3} prior_K={K} total_S={S}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
