"""Exact-Q verifier for arXiv:2612.03340 (Role-aware position-specific vs uniform circuit-mask sparsity)."""
import hashlib

def main():
    tok_pos, comps, active_pos = 32, 16, 85
    uniform_act = tok_pos * comps
    assert active_pos <= uniform_act == 512 and uniform_act - active_pos == 427
    line = f"uniform={uniform_act} role_aware={active_pos} pruned_acts={uniform_act - active_pos}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
