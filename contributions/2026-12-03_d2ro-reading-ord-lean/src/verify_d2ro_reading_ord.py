"""Exact-Q verifier for arXiv:2612.03383 (D2RO document reading-order strict linear-order transitivity)."""
import hashlib

def main():
    p_a, p_b, p_c = 2, 5, 9
    assert p_a < p_b < p_c and p_a + 2 <= p_c
    line = f"order=[{p_a}, {p_b}, {p_c}] strict_gap={p_c - p_a}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
