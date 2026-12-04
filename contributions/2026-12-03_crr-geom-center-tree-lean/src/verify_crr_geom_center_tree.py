"""Exact-Q verifier for arXiv:2612.02489 (Recombining CRR binomial tree quadratic node count)."""
import hashlib

def main():
    n = 50
    total_nodes = (n + 1) * (n + 2) // 2
    next_nodes = (n + 2) * (n + 3) // 2
    assert total_nodes == 1326 and next_nodes - total_nodes == n + 2
    line = f"steps={n} crr_nodes={total_nodes} next_step_delta={n + 2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
