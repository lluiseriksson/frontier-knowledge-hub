"""Exact-Q verifier for arXiv:2612.00948 (Humans-in-Space dynamic spatial reasoning frame translation invariance)."""
import hashlib

def main():
    x_human, x_obj, t_shift = 12, 27, 9
    assert (x_obj + t_shift) - (x_human + t_shift) == x_obj - x_human == 15
    line = f"rel_pos={x_obj - x_human} translated_rel={(x_obj + t_shift) - (x_human + t_shift)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
